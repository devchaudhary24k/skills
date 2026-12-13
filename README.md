# skills

Agent skills for Claude Code and other agents that support the `SKILL.md` format.

## blog-writer

Writes blog posts that read like a knowledgeable person wrote them and are built to rank in search and get cited in AI answers. It specializes in technical and developer content: tutorials, engineering deep dives, postmortems, migration write-ups, explainers, comparisons, and opinion pieces. It also handles general niches and rewrites of existing posts.

What it does:

- Pins down the brief and asks the author for the first-hand material that makes a post credible: what they tried first, what it cost, what they still don't know.
- Checks what already ranks and names the post's information gain before outlining.
- Drafts from patterns measured across 87 top-ranking, human-written articles (35 of them developer posts).
- Edits out AI-writing tells, audits every fact as supplied, verifiable, or invented, and runs code samples.
- Finishes with an on-page SEO and AI-answer pass: title, meta description, keyword placement, extractable answers, schema, and link suggestions.
- Ships a stdlib-only Python checker, `scripts/blog_lint.py`, calibrated on 40 human dev posts.

### Install

With the [skills CLI](https://skills.sh):

```bash
npx skills add devchaudhary24k/skills --skill blog-writer
```

Or manually, for Claude Code:

```bash
git clone https://github.com/devchaudhary24k/skills.git
cp -r skills/skills/blog-writer ~/.claude/skills/
```

The checker needs Python 3.9 or newer and no packages:

```bash
python3 ~/.claude/skills/blog-writer/scripts/blog_lint.py draft.md --keyword "primary keyword"
python3 ~/.claude/skills/blog-writer/scripts/blog_lint.py --selftest
```

### Use

The skill is manual-only (`disable-model-invocation: true`): the agent never loads it on its own. Invoke it with the slash command and your request, for example:

- `/blog-writer Write up our move from Redis to Postgres for the eng blog. Here's what happened: ...`
- `/blog-writer Need a post targeting "postgres partial index" for backend devs.`
- `/blog-writer Rewrite this post so it sounds less like AI, keep the code and the slug.`

## License

MIT. `blog-writer` condenses guidance from three MIT-licensed projects; see [skills/blog-writer/THIRD_PARTY_NOTICES.md](skills/blog-writer/THIRD_PARTY_NOTICES.md).
