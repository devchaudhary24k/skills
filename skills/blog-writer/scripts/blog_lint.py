#!/usr/bin/env python3
"""Lint a Markdown blog draft for AI-writing tells and basic on-page SEO.

Stdlib only. Usage:
    python3 blog_lint.py draft.md [--keyword "primary keyword"]
    python3 blog_lint.py --selftest

The report is a gauge for the editing pass, not a verdict. A clean report does not
prove a draft reads as human; a flagged line is a place to look, not an automatic fix.
"""
from __future__ import annotations

import argparse
import re
import statistics
import sys

# Words models overuse (humanizer §12, clean-user-facing-text lever 2, plus blog clichés).
AI_WORDS = [
    "delve", "tapestry", "testament", "underscore", "underscores", "pivotal", "crucial",
    "intricate", "intricacies", "meticulous", "meticulously", "showcase", "showcasing",
    "vibrant", "bolster", "bolstered", "garner", "interplay", "enduring", "seamless",
    "seamlessly", "multifaceted", "myriad", "paradigm", "leverage", "leveraging", "harness",
    "empower", "empowering", "elevate", "unlock", "unleash", "game-changer", "game changer",
    "realm", "embark", "navigate the", "landscape", "robust", "foster", "fostering",
    "holistic", "synergy", "cutting-edge", "ever-evolving", "revolutionize", "transformative",
    "nestled", "breathtaking", "must-visit", "treasure trove", "deep dive", "additionally",
    "furthermore", "moreover", "in today's", "fast-paced world", "digital age",
    "it's important to note", "it is important to note", "it's worth noting",
    "in conclusion", "to sum up", "in summary", "at the end of the day", "a testament to",
    "plays a crucial role", "plays a key role", "stands as", "serves as",
    # seo-audit ai-writing-detection list, minus words common in human dev prose
    "utilize", "utilise", "utilizing", "facilitate", "streamline", "unveil", "endeavor", "endeavour",
    "ascertain", "elucidate", "groundbreaking", "notwithstanding", "that being said",
    "with that in mind", "to put it simply", "in essence", "all things considered",
    "in the final analysis", "in an era of", "in the realm of", "functions as", "boasts",
]
STAGED = [
    r"\bhere'?s the thing\b", r"\blet'?s dive\b", r"\blet'?s break (this|it) down\b",
    r"\bwithout further ado\b", r"\bthe truth is\b", r"^\s*honestly\?", r"\bspoiler( alert)?:",
    r"\bbuckle up\b", r"\bhere'?s what you need to know\b", r"\bthe (hard|best|real) part\b",
    r"\bwhether you'?re an? .{1,40} or an? \b", r"\bthat'?s where .{1,30} comes in\b",
    r"\bread that again\b", r"\blet that sink in\b", r"\bat its core\b",
    r"(?:^|[.!?]\s+)by (understanding|leveraging|using|following|implementing|mastering) [^,.]{1,60}, you (can|will|'ll)\b",
    r"\bimagine a world where\b", r"\bthis begs the question\b",
]
CONTRAST = [
    r"\bnot (just|only|merely|simply)\b[^.?!]{1,80}\bbut\b",
    r"\bit'?s not (about )?[^.?!,;]{1,40}[,;] it'?s\b",
    r"\bisn'?t (just )?about\b",
    r"\bthis (doesn'?t|does not) mean\b",
]
RESIDUE = [
    r"\bi hope this helps\b", r"\blet me know if\b", r"\bgreat question\b", r"^\s*certainly!",
    r"\bas an ai\b", r"\bhappy (writing|cooking|coding|travels|investing)!",
]
# Found by a blind reviewer in lint-clean AI posts (Dec 2026); rare in 40 human dev posts.
SIGNPOST = [
    r"\b(is|are|it'?s|they'?re) (all )?below\b", r"\bbelow,? with\b", r"\bthe (table|list|section|code|chart) below\b",
    r"\bthis (post|article|guide) (covers|walks|explains|shows|looks)\b",
    r"\bin this (post|article|guide),? (i|we)('ll| will)\b", r"\b(two|three|a few) (notes|things) (on|about)\b",
    r"\bmore on (that|this) (below|later|in a (minute|moment|bit))\b", r"\b(see|shown|covered) below\b",
]
REVEAL = re.compile(r"^(that'?s|that is|it'?s|it is|it was|that was|this is|this was) "
                    r"(the|exactly|what|why|how|everything|where|precisely)\b[^.?!]{0,25}[.!]$", re.I)
STAMP = [r"\bevery (rule|claim|number|figure|example|command|directive)\b[^.]{0,50}\b(checked|verified|tested)\b",
         r"\b(checked|verified) against (rfc|the spec|the docs|mdn)"]
STOCK_END = re.compile(r"^#{2,3}\s+(should you\b|key takeaways|final thoughts|the bottom line|in conclusion)", re.I)
PLACEHOLDER = re.compile(r"\[[^\]\n]*\b(author|todo|tbd|tk|confirm|fill in|coach|editor)\b[^\]\n]*\](?!\()", re.I)
INTENSIFIERS = re.compile(r"\b(really|truly|incredibly|absolutely|extremely|undoubtedly|obviously|basically|essentially)\b", re.I)
# Invisible format characters (zero-width space, bidi controls, BOM, soft hyphen); ZWJ/ZWNJ are skipped because
# emoji sequences and some scripts need them. NBSP is reported separately as info.
INVISIBLE = re.compile("[\u00ad\u200b\u200e\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff]")
LOOKALIKE = re.compile(r"\b(?=\w*[A-Za-z])(?=\w*[\u0400-\u04ff\u0370-\u03ff])\w+\b")
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")
SMALL = {"a", "an", "the", "and", "or", "but", "for", "nor", "of", "on", "in", "to", "vs", "at", "by", "with", "is"}


def strip_code(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`]*`", "", text)


NOTES = re.compile(r"^\s*(#+\s*|\*\*)editor notes", re.I)


def prose_lines(text: str) -> list[tuple[int, str]]:
    """Post body only: skips YAML frontmatter, code fences, and the editor-notes block."""
    out, in_fence = [], False
    lines = text.splitlines()
    start = 0
    if lines and lines[0].strip() == "---":
        end = next((i for i, l in enumerate(lines[1:], 1) if l.strip() == "---"), 0)
        start = end + 1
    for i, line in enumerate(lines[start:], start + 1):
        if NOTES.match(line):
            break
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append((i, re.sub(r"`[^`]*`", "", line)))
    return out


def sentences(prose: str) -> list[str]:
    body = "\n".join(l for l in prose.splitlines()
                     if l.strip() and not l.lstrip().startswith(("#", "|", "---", "![")))
    body = re.sub(r"^\s*([-*]|\d+\.)\s+", "", body, flags=re.M)
    parts = re.split(r"(?<=[.!?])\s+|\n+", body)
    return [p for p in parts if len(p.split()) >= 2]


def is_title_case(h: str) -> bool:
    words = [w for w in re.findall(r"[A-Za-z][\w'-]*", h)]
    if len(words) < 4:
        return False
    rest = [w for w in words[1:] if w.lower() not in SMALL]
    return bool(rest) and sum(w[0].isupper() for w in rest) / len(rest) > 0.8


def lint(text: str, keyword: str | None = None) -> dict:
    lines = prose_lines(text)
    prose = "\n".join(l for _, l in lines)
    words = re.findall(r"[A-Za-z0-9][\w'’-]*", prose)
    heads = [(n, l) for n, l in lines if re.match(r"^#{1,6}\s", l)]
    h1 = [l for _, l in heads if l.startswith("# ")]
    h2 = [l for _, l in heads if l.startswith("## ")]
    sents = sentences(prose)
    lens = [len(s.split()) for s in sents]
    mean = statistics.mean(lens) if lens else 0
    cv = statistics.pstdev(lens) / mean if len(lens) > 1 and mean else 0

    hits: dict[str, list[str]] = {k: [] for k in (
        "dashes", "curly_quotes", "ai_words", "staged_openers", "not_x_but_y",
        "chatbot_residue", "bold_label_lists", "title_case_headings", "emoji_headings",
        "long_paragraphs", "exclamations", "signposting", "dramatic_reveals",
        "credibility_stamps", "stock_ending", "placeholders", "invisible_chars", "lookalike_words",
        "nbsp", "intensifiers")}
    dash_count = 0
    for n, l in lines:
        low = l.lower()
        if INVISIBLE.search(l):
            hits["invisible_chars"].append(f"L{n}:" + ",".join(f"U+{ord(c):04X}" for c in set(INVISIBLE.findall(l))))
        if LOOKALIKE.search(l):
            hits["lookalike_words"].append(f"L{n}:{LOOKALIKE.search(l).group(0)}")
        if "\u00a0" in l:
            hits["nbsp"].append(f"L{n}")
        for m in INTENSIFIERS.finditer(l):
            hits["intensifiers"].append(f"L{n}:{m.group(0).lower()}")
        d = len(re.findall(r"—|\s–\s|\s--\s", l))
        if d:
            dash_count += d
            hits["dashes"].append(f"L{n}")
        if re.search("[“”‘’]", l):
            hits["curly_quotes"].append(f"L{n}")
        for w in AI_WORDS:
            if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", low):
                hits["ai_words"].append(f"L{n}:{w}")
        for pat, key in [(STAGED, "staged_openers"), (CONTRAST, "not_x_but_y"), (RESIDUE, "chatbot_residue")]:
            for p in pat:
                if re.search(p, low):
                    hits[key].append(f"L{n}:{re.search(p, low).group(0)[:40]}")
        if re.match(r"^\s*([-*]|\d+\.)\s+\*\*[^*]+\*\*\s*[:—-]", l) or re.match(r"^\s*([-*]|\d+\.)\s+\*\*[^*]+:\*\*", l):
            hits["bold_label_lists"].append(f"L{n}")
        if re.match(r"^#{1,6}\s", l):
            if is_title_case(l.lstrip("# ")):
                hits["title_case_headings"].append(f"L{n}")
            if EMOJI.search(l):
                hits["emoji_headings"].append(f"L{n}")
        if l.count("!") and not l.lstrip().startswith(("#", "|")):
            hits["exclamations"].append(f"L{n}")
        for p in SIGNPOST + STAMP:
            m = re.search(p, low)
            if m:
                hits["signposting" if p in SIGNPOST else "credibility_stamps"].append(f"L{n}:{m.group(0)[:40]}")
        if STOCK_END.match(l):
            hits["stock_ending"].append(f"L{n}:{l.strip()[:40]}")
        if PLACEHOLDER.search(l):
            hits["placeholders"].append(f"L{n}:{PLACEHOLDER.search(l).group(0)[:40]}")
        if not l.lstrip().startswith(("#", "|")):
            for sent in re.split(r"(?<=[.!?])\s+", l.strip()):
                if len(sent.split()) <= 6 and REVEAL.match(sent):
                    hits["dramatic_reveals"].append(f"L{n}:{sent[:40]}")
    plens, singles = [], 0
    for para in re.split(r"\n\s*\n", prose):
        p = para.strip()
        if p and not p.startswith(("#", "|", "-", "*", "1.", "![")):
            plens.append(len(p.split()))
            singles += len(re.split(r"(?<=[.!?])\s+", p)) == 1
            if len(p.split()) > 110:
                hits["long_paragraphs"].append(p[:50].replace("\n", " ") + "...")
    pcv = statistics.pstdev(plens) / statistics.mean(plens) if len(plens) > 2 else 0

    report = {
        "words": len(words), "h1": len(h1), "h2": len(h2),
        "sentences": len(lens), "mean_sentence_len": round(mean, 1),
        "sentence_len_cv": round(cv, 2), "paragraphs": len(plens),
        "paragraph_len_cv": round(pcv, 2), "one_sentence_paragraphs": round(singles / max(len(plens), 1), 2),
        "dashes_per_1k": round(1000 * dash_count / max(len(words), 1), 1),
        "hits": {k: v for k, v in hits.items() if v},
    }
    if keyword:
        kw = keyword.lower()
        first100 = " ".join(words[:100]).lower()
        kw_count = len(re.findall(re.escape(kw), prose.lower()))
        report["keyword"] = {
            "in_h1": any(kw in h.lower() for h in h1),
            "in_first_100_words": kw in first100,
            "in_an_h2": any(kw in h.lower() for h in h2),
            "count": kw_count,
            "density_pct": round(100 * kw_count / max(len(words), 1), 2),  # occurrences per 100 words, as Yoast and most SEO tools count it
        }
    return report


def warnings(r: dict) -> list[str]:
    # Limits calibrated on 40 human-written, top-ranking developer posts (Dec 2026):
    # sentence-length CV 0.43-0.75; stock words at most ~1 per 600 words; dashes median ~1/1k,
    # most posts 0-3/1k; signposting ~1/1k.
    w = []
    if r["h1"] != 1:
        w.append(f"expected exactly one H1, found {r['h1']}")
    if r["sentences"] >= 15 and r["sentence_len_cv"] < 0.40:
        w.append(f"sentence lengths too even (CV {r['sentence_len_cv']}); human posts run 0.43-0.75")
    per = max(1, r["words"] // 600)
    if r["dashes_per_1k"] > 3:
        w.append(f"dash density {r['dashes_per_1k']}/1k words; human dev posts mostly run 0-3")
    limits = {"invisible_chars": 0, "lookalike_words": 0, "chatbot_residue": 0, "credibility_stamps": 0, "stock_ending": 0, "placeholders": 0,
              "dramatic_reveals": 1, "signposting": max(1, r["words"] // 1000), "emoji_headings": 0, "staged_openers": 0,
              "not_x_but_y": per, "bold_label_lists": 3, "ai_words": per, "long_paragraphs": 1}
    for k, lim in limits.items():
        n = len(r["hits"].get(k, []))
        if n > lim:
            w.append(f"{k}: {n} (limit {lim})")
    kw = r.get("keyword")
    if kw:
        if not kw["in_h1"]:
            w.append("keyword missing from H1")
        if not kw["in_first_100_words"]:
            w.append("keyword missing from first 100 words")
        if kw["density_pct"] > 2.5:
            w.append(f"keyword density {kw['density_pct']}% looks stuffed")
    return w


def print_report(r: dict) -> None:
    print(f"words={r['words']} h1={r['h1']} h2={r['h2']} sentences={r['sentences']} "
          f"mean_len={r['mean_sentence_len']} cv={r['sentence_len_cv']}")
    print(f"paragraphs={r['paragraphs']} paragraph_cv={r['paragraph_len_cv']} "
          f"one_sentence_paragraphs={r['one_sentence_paragraphs']} dashes_per_1k={r['dashes_per_1k']} "
          f"(human dev posts: paragraph_cv ~0.7, one-sentence ~0.3-0.45, dashes ~1/1k)")
    if "keyword" in r:
        print("keyword:", r["keyword"])
    for k, v in r["hits"].items():
        print(f"{k} ({len(v)}): {', '.join(v[:12])}{' ...' if len(v) > 12 else ''}")
    w = warnings(r)
    print("(info only: curly_quotes, exclamations, title_case_headings, nbsp, intensifiers; "
          "follow the site's house style, and cut intensifiers that carry no meaning)")
    if not r["hits"].get("dashes") and not r["hits"].get("exclamations") and r["words"] > 800:
        print("(info: no dashes and no exclamation marks at all; a blind reviewer read that as a tell)")
    print("\nWARNINGS:" if w else "\nNo warnings.")
    for x in w:
        print(" -", x)


def selftest() -> None:
    bad = ("# The Ultimate Guide To Delving Into Sourdough\n\nIn today's fast-paced world, baking "
           "isn't just about bread — it's about connection. Let's dive in!\n\n"
           "- **Flour:** use bread flour\n\nI hope this helps!\n")
    r = lint(bad, keyword="sourdough")
    for k in ("dashes", "ai_words", "staged_openers", "not_x_but_y", "chatbot_residue",
              "bold_label_lists", "title_case_headings"):
        assert r["hits"].get(k), k
    assert r["keyword"]["in_h1"]
    good = ("---\ntitle: x\n---\n# How to feed a sourdough starter\n\nFeed it once a day at room temperature. "
            "I use 50 g flour and 50 g water, and it doubles in about six hours.\n\n"
            "```\n# not a heading — code\n```\n\n**Editor notes**\n\n- **Delve:** — robust\n")
    r2 = lint(good, keyword="sourdough starter")
    assert not r2["hits"].get("dashes") and not r2["hits"].get("ai_words"), r2
    assert r2["h1"] == 1 and r2["keyword"]["in_first_100_words"]
    assert not r2["hits"].get("bold_label_lists"), r2
    staged = ("# Moving our queue\n\nWe tried autovacuum first. It was the mistake. Both are below, with numbers. "
              "Every rule below is checked against RFC 9111. [Author: p99 after?]\n\n## Should you do this?\n\nMaybe.\n")
    r3 = lint(staged)
    for k in ("dramatic_reveals", "signposting", "credibility_stamps", "stock_ending", "placeholders"):
        assert r3["hits"].get(k), (k, r3["hits"])
    assert not lint("# x\n\nThat's fine. It was raining. See [the docs](https://x.y).\n")["hits"].get("dramatic_reveals")
    r4 = lint("# T\n\nZero\u200bwidth and a Cyrillic \u0430pple. By using this tool, you can win.\n")
    for k in ("invisible_chars", "lookalike_words", "staged_openers"):
        assert r4["hits"].get(k), (k, r4["hits"])
    print("selftest ok")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("path", nargs="?")
    ap.add_argument("--keyword")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
        sys.exit(0)
    if not a.path:
        ap.error("path required")
    text = sys.stdin.read() if a.path == "-" else open(a.path, encoding="utf-8").read()
    print_report(lint(text, a.keyword))
