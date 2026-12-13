# SEO and AI-answer checklist for a single post

Use in step 3 (title, outline) and step 6 (final pass). Condensed from seo-audit, ai-seo, and content-strategy (coreyhaines31/marketingskills, MIT) and from what the studied ranking posts actually do. This covers one post's on-page work; for site-wide audits, technical SEO, or AI-visibility tracking, use those skills directly.

## Contents
1. Search intent and the information-gain test
2. Titles, H1, slug, meta description
3. Keyword placement
4. Structure that ranks and gets extracted
5. Trust signals (E-E-A-T)
6. Links, images, schema
7. Final checklist

## 1. Search intent and the information-gain test

Search the keyword before writing. The results page tells you the format Google rewards (list, how-to, comparison, definition, review, tool), the words searchers expect ("best", "free", "vs", a year), and the gap. Match the format, use the expected words, and differentiate on the gap.

Write one sentence: "This post adds ___, which none of the top results have." Candidates: original data or testing, a worked example with real numbers, a clearer or faster answer, a firm verdict where others hedge, a more current fact, a better tool or template, a perspective from real experience. No sentence, no post yet.

Decide whether the post is **searchable** (captures existing demand: a query, matched intent, full coverage) or **shareable** (creates demand: a novel insight, original data, a well-argued challenge to conventional wisdom, an honest story people learn from), or both. Search first; most posts should be searchable, and the best also give people a reason to share them.

Buyer-stage modifiers help pick the angle: awareness ("what is", "how to"), consideration ("best", "vs", "alternatives"), decision ("pricing", "review"), implementation ("template", "tutorial", "setup").

## 2. Titles, H1, slug, meta description

Default title structure: `[query] + [reason to click] + [brand if it helps]`, about 50 to 60 characters, important words in the first 50.

| Post type | Title pattern | Example shape |
|---|---|---|
| How-to | `How to [task]` / `How to [task] without [obstacle]` / `How to [task] (+ free [asset])` | How to Clean a Cast Iron Skillet (Without Ruining It) |
| Definition | `What is [term]? [short payoff]` | What Is Zone 2 Training? How to Find Yours |
| Listicle | `[N] [things] for [audience/goal]` | 12 Email Marketing Tips That Survived Our Own Tests |
| Best-of | `The [N] Best [things] of [year]` / `Best [things] for [use]` | The Best Office Chairs for Back Pain (2026) |
| Comparison | `[A] vs [B]: [the deciding difference]` | Notion vs Obsidian: Which One Fits How You Think |
| Guide | `[Topic]: a [complete/beginner's] guide for [audience]` | Sourdough for Beginners: A No-Stress Guide |
| Troubleshooting | `How to fix [problem]` / `[error]: what it means and how to fix it` | |
| Recipe | `[Adjective that's earned] [dish]` / `The Best [dish]` with a qualifier | Chewy Brown Butter Chocolate Chip Cookies |

Rules:
- Use "free", a number, or a year only when the content delivers it. A "2026" title on stale content breaks a promise.
- Bracketed or parenthetical suffixes catch sub-intents: "[definition + formula]", "(+ Free Template)", "(Start to Finish)".
- Experience in the title wins clicks when it's true: "What a decade of X taught me about Y", "I tried X for 30 days".
- The H1 can be plainer than the SEO title, but both describe the same topic. The slug is short, lowercase, hyphenated, keyword-based, with no year (so the URL survives updates).
- Meta description: about 140 to 160 characters, plain language, says what the reader gets, includes the keyword once. No "In this article". Google rewrites it often; write it anyway.
- Avoid "Ultimate", "Complete Guide to Everything", keyword repetition, and brand-first titles for unknown brands.

## 3. Keyword placement

Place the primary keyword (or its closest natural form) in: the title, the H1, the first 100 words, at least one H2, the slug, and the meta description. Elsewhere use natural variants and related terms; the ranking posts alternate freely ("links / backlinks / link building"). Density above about 2.5% reads stuffed, and keyword stuffing measurably reduces AI-answer visibility (Princeton GEO study, KDD 2024: about -8%).

Don't force the exact keyword into every H2. Consumer how-to and medical sites do it; in expert, dev, and essay content it reads machine-written. One or two H2s with the keyword, the rest written for the reader.

## 4. Structure that ranks and gets extracted

AI engines (AI Overviews, ChatGPT, Perplexity) pull passages, not pages, and Google's featured snippets do the same. What helps both readers and extraction:

- **Answer first.** For queries with a short answer, the first 1 to 3 sentences answer it plainly (a number, a definition, a verdict). Then nuance.
- **Each H2 opens with its own answer** in a passage of roughly 40 to 60 words that makes sense quoted alone: name the subject instead of "it" or "this".
- **Question-shaped H2s** where readers ask questions (mirror "People also ask"). Statement or opinion H2s are fine elsewhere.
- **Tables** for comparisons and specs. **Numbered lists** for steps. **Short paragraphs** for everything else.
- **A TOC or jump links** for posts over about 1,500 words; **a quick-answer or key-takeaways box** near the top for informational posts.
- **FAQ section** only when there are real follow-up questions the body didn't answer (from "People also ask" or forum threads). Each answer leads with a direct sentence, 40 to 100 words.
- **Stats with named sources and dates**, **quotes from named people with titles**: in the GEO study these raised AI visibility roughly 30 to 40%. Never invent either. For technical posts, add version numbers and dates for tools, link official docs, and use exact terminology.
- **Format choice is volatile for AI citations.** In August 2026 ChatGPT sharply cut citations of listicles (about -50%) and comparison pages (about -32%) in favor of primary and official sources; comparisons still do well on Google AI Overviews, Gemini, and Perplexity. Original data, definitive guides, and owned official pages (docs, pricing) hold up across engines. Being cited is not being recommended: a self-promotional "best [category]" list from a little-known brand often gets cited in answers that recommend competitors.
- **Heading levels nest**: one H1, H2s under it, H3s under H2s, no skipped levels.

Google explicitly warns against chopping content into tiny fragments for AI. Normal paragraphs under good headings are the target.

Length: match the competition and the intent, not a word target. Studied ranking posts ran from 250 words (a precise FAQ answer) to 8,000 (a pillar guide); length didn't predict rank, completeness and directness did.

## 5. Trust signals (E-E-A-T)

Google's quality guidelines weight experience, expertise, authoritativeness, and above all trust. On the page that means:

- A named author with relevant credentials or experience, and a short bio. For health, finance, legal, and safety topics: a reviewer with credentials when the publisher has one, and a visible "last updated" date.
- First-hand evidence: what was tested, how, for how long, with what result, including unflattering results.
- Named sources with links. Primary sources (studies, official docs, regulators, manufacturer specs) beat summaries of them.
- Disclosures: affiliate links, sponsorships, "educational, not advice" for finance, "talk to a doctor if..." with concrete triggers for health.
- Change the visible updated date only after substantive edits, never for a typo fix, and never change the original publish date.

## 6. Links, images, schema

- **Internal links:** suggest 3 to 6 links to related posts on the same site with descriptive anchor text (not "click here"). Link up to the pillar page if one exists.
- **External links:** link the primary sources behind every stat and claim. Linking out to authorities is normal on ranking posts.
- **Images:** suggest where screenshots, process photos, charts, or comparison graphics belong, with descriptive alt text that says what the image shows. Real photos and screenshots are an experience signal; stock photos add nothing.
- **Distribution hooks:** write a few H2s and stats that stand on their own, and put 2 or 3 of them in the editor notes as ready-to-post snippets (one line each) for social or a newsletter. One strong post distributed beats three posts nobody sees.
- **Schema:** suggest `BlogPosting` or `Article` (author, dates) for every post; `HowTo` for step posts; `FAQPage` when there's a real FAQ; `Recipe` for recipes; `Review`/`Product` for reviews; `ItemList` for roundups. Schema helps parsing; it doesn't create rankings.

## 7. Final checklist

- [ ] Format matches what ranks for the query
- [ ] Information-gain sentence is true of the finished post
- [ ] Title 50 to 60 chars, query near the front, promise kept
- [ ] One H1; keyword in title, H1, first 100 words, an H2, slug, meta
- [ ] Answer to the query in the first 100 words
- [ ] Each H2 opens with a self-contained answer passage
- [ ] Every stat and quote has a named, real source; nothing invented
- [ ] Trust elements present for YMYL topics (credentials, date, see-a-professional triggers, disclosures)
- [ ] Number of items in the title equals the number in the body
- [ ] Internal and external link suggestions, image and alt suggestions, schema type in editor notes
