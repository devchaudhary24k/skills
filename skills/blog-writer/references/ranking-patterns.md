# Ranking patterns: what 87 top articles actually do

Research behind this skill, December 2026. 87 articles: 35 technical/developer, 10 marketing/SaaS, 11 personal finance, 11 health/fitness, 11 food/travel/home/parenting, 9 reviews and essays. Each was chosen because it ranked near the top for a real query (positions taken from a US web search index, which approximates Google), or because it is a famous, heavily linked evergreen post. Pages that read as AI-written or AI-polished were dropped and replaced.

Use this file to calibrate a post for its niche. For developer content, `dev-blogs.md` has the detailed version.

## What held in every niche

1. **The answer, or the reason to keep reading, comes within three sentences.** No winner opened with history, a definition of the obvious, or "In today's world".
2. **Paragraphs of 1 to 3 sentences**, with an occasional one-liner that adds a fact or a turn.
3. **Concrete numbers everywhere**, usually with a reason attached ("77% hydration if your kitchen is humid", "$2,800 + $3,300 + $2,900").
4. **A point of view.** The best posts decide for the reader, say what doesn't work, and tell some readers to skip the advice. Neutral, complete, voiceless pages ranked mainly on domain authority, which a small site can't borrow.
5. **Proof that's slightly unflattering**: low results, the author's own bug, flaws in the top pick, what didn't work. AI drafts almost never contain this.
6. **Length follows intent.** Winners ranged from 250 words (Examine's creatine FAQ) and 420 words (King Arthur's cast iron) to 8,000 (HubSpot landing pages) and 10,000 (Wait But Why). Length did not predict rank.
7. **The keyword sits in the title, the H1, the first sentence or two, and one to three headings.** The body uses the natural noun ("the pan", "links", "the index").
8. **Endings give the last useful thing**: a verdict, an instruction, a reframe, a next step. The weakest pages ended on recaps, "So there you have it", or hype.

## By niche

**Developer / technical (35).** Mental model before syntax; real commands, output, and versions; gotchas named out loud; coined rules ("Golden Rule of Rebasing"); engineering posts show what failed, with numbers. Corporate tutorial sites repeat the keyword in question H2s and stay neutral; personal and engineering blogs use first person, opinions, story headings, and earn links. See `dev-blogs.md`.

**Marketing / SaaS (10).** First person is the norm (8 of 10 use "I" for real practice). Hooks: an own-data shock stat, credibility through volume or scars ("I've sent thousands of cold emails"), or a story from an unexpected domain (a bassist explaining churn through ticket sales). Headings carry opinion ("Easy, but kinda worthless?"). Real tools with prices, screenshots with source captions, a template or calculator as the CTA. Avoid "Benefits of X" sections and "Final thoughts" recaps.

**Personal finance (11, YMYL).** Answer before the fold, often in a quick-answer or key-takeaways box. Real arithmetic with uneven numbers is the proof of expertise. Thresholds pinned to a tax year. Corporate sites stack named authors, CFP/J.D. reviewers, dates, and disclosures; personality blogs substitute first-hand stakes (their own retirement, their own wrong call). The page decides: "better if... / better if...". High-stakes decisions hand off to a professional.

**Health / fitness (11, YMYL).** H1 is the query. Answer in sentence one. Numbers in both units with a worked example for a named person. Studies described by year, design, size, quality, and weak evidence admitted. A real "when to see a doctor" section with concrete triggers. Expert-voice sites (Stronger By Science, Precision Nutrition) beat corporate medical sites on memorability: one big idea, a real case, verdicts.

**Food / travel / home / parenting (11).** Short intros; a jump-to-recipe link; no life-story preamble in any winner. Experience shows as failures and iteration ("resting dough for days produced no noticeable improvement"). Weights next to volumes, temperatures, addresses, prices, local timing. Verdicts per entry. Niche furniture: printable recipe card, at-a-glance boxes (time/skill/cost, plant facts), credentialed bylines and disclaimers for parenting. Two big-media pages that ranked on authority read like AI drafts (triads, "transform your space", step counts that don't match the title), which makes them the anti-model.

**Reviews and comparisons (4).** Verdict and budget pick within three paragraphs. Per-product blocks with specs, pros and cons, lived use, and "who this is for". "Also tested" entries each say why they lost. How-we-test section. Comparisons end "Choose A if... / Choose B if..." and never call a tie. Experience shows through small checkable details (a $30 caster upgrade).

**Essays, productivity, careers (5).** Open with a question, claim, statistic, or parody, then show the author's personal stake. Coined handles (Instant Gratification Monkey, motivation wave). Every abstract tip gets a concrete swap ("Rather than 50 pushups, start with 5"). Headings optional. End on a challenge or a reframe.

## Sources

Developer / technical:
- atlassian.com/git/tutorials/merging-vs-rebasing
- joshwcomeau.com/css/interactive-guide-to-grid/
- joshwcomeau.com/css/interactive-guide-to-flexbox/
- cloudflare.com/learning/access-management/what-is-a-vpn/
- freecodecamp.org/news/docker-vs-vm-key-differences-you-should-know/
- dmitripavlutin.com/react-useeffect-explanation/
- tomsguide.com/how-to/how-to-speed-up-windows-11
- simonwillison.net/2023/May/2/prompt-injection-explained/
- simonwillison.net/2023/Sep/30/cli-tools-python/
- martinfowler.com/articles/microservices.html
- martinfowler.com/articles/feature-toggles.html
- jvns.ca/blog/2024/03/08/how-head-works-in-git/
- jvns.ca/blog/2024/02/16/popular-git-config-options/
- howtogeek.com/devops/what-does-kubernetes-do-and-when-should-you-use-it/
- overreacted.io/a-complete-guide-to-useeffect/
- overreacted.io/before-you-memo/
- kentcdodds.com/blog/common-mistakes-with-react-testing-library
- stripe.com/blog/idempotency
- brandur.org/idempotency-keys
- discord.com/blog/why-discord-is-switching-from-go-to-rust
- vercel.com/blog/turborepo-migration-go-rust
- css-tricks.com/snippets/css/a-guide-to-flexbox/
- tiangolo.com/guides/virtual-environments/
- javascript.info/event-loop
- frontendmasters.com/blog/intro-to-postgres-indexes/
- samwho.dev/load-balancing/
- joelonsoftware.com (The Absolute Minimum Every Software Developer Must Know About Unicode)
- adamwathan.me/css-utility-classes-and-separation-of-concerns/
- figma.com/blog/how-figmas-multiplayer-technology-works/
- fly.io/blog/sqlite-internals-btree/
- blog.cloudflare.com (How we built Pingora)
- baeldung.com/java-optional
- devcenter.heroku.com/articles/postgresql-indexes
- matklad.github.io/2021/02/06/ARCHITECTURE.md.html
- github.blog (How we scaled the GitHub API with a sharded, replicated rate limiter in Redis)

Dropped after reading: realpython.com/python-f-strings (2026 refresh reads AI-polished); several dev.to "why we switched from Go to Rust" posts (read as generated).

Marketing / SaaS: HubSpot (keyword research, landing pages, churn rate), Ahrefs (keyword research, backlinks, press release), Mailtrap (email marketing tips), Zapier (email best practices), Close (cold email templates), DreamHost (how to start a blog).

Personal finance: Ramsey (50/30/20), Mr. Money Mustache (math of early retirement), Fidelity and Motley Fool (Roth vs traditional IRA), I Will Teach You To Be Rich (salary negotiation), Experian (emergency fund, building credit), LegalZoom (start an LLC), Art of Manliness (index funds), Harvard PON (salary negotiation), JL Collins (stock series).

Health / fitness: Cleveland Clinic (fall asleep fast, overthinking), Sleep Foundation (fall asleep fast), Healthline (protein per day, magnesium and sleep), Harvard Health (protein), Examine (creatine), Stronger By Science (three laws of protein), TrainingPeaks (zone 2), Marathon Handbook (start running), Precision Nutrition (intermittent fasting).

Food / travel / home / parenting: Once Upon a Chef (chocolate chip cookies), The Perfect Loaf (beginner sourdough), Alexandra's Kitchen (pizza dough), King Arthur (clean cast iron), Pack Hacker (pack a carry-on), Time Out (Lisbon), Nomadic Matt (budget travel), Bob Vila (grow tomatoes, paint a room), Epic Gardening (tomatoes), Taking Cara Babies (sleep training).

Reviews / essays: Tom's Guide (noise-cancelling headphones, office chairs), Zapier (Obsidian vs Notion), TechRadar (Kindle vs Kobo), Paul Graham (How to Do Great Work), James Clear (habit guide), Ali Abdaal (learn anything faster), Wait But Why (procrastination), Grammarly (cover letter).
