# Technical and developer blog posts

This is the main niche for this skill. Read it in full for any post about software, infrastructure, data, security, AI engineering, developer tools, or how a team built something. It is drawn from 35 human-written, top-ranking or widely linked developer posts (list in `ranking-patterns.md`). Pages that read as AI-written or AI-polished were dropped from the study.

## Contents
1. What dev readers want
2. Pick the dev archetype
3. Openings that work on developers
4. Structure and headings
5. Code, commands, and artifacts
6. Voice and wording
7. Proof, numbers, and honesty
8. Endings
9. SEO for dev content
10. Dev-specific tells to remove
11. Measured texture of the corpus

## 1. What dev readers want

Developers skim for the answer, then read carefully if the post earns it. They distrust marketing, notice wrong details at once, and share posts that taught them a mental model or saved them a day of debugging. Three things decide whether a dev post is good:

- **Correctness they can verify**: real commands, real output, versions, numbers.
- **A model of how the thing works**, not only steps.
- **Honesty about trade-offs and failures**: what broke, what it cost, when not to do this.

## 2. Pick the dev archetype

| Archetype | Example posts studied | Skeleton |
|---|---|---|
| **Tutorial / how-to** | tiangolo "Virtual Environments", Heroku "Efficient Use of PostgreSQL Indexes", Baeldung "Guide to Java Optional", Atlassian "Merging vs rebasing" | Short version first → prerequisites/scope → steps with commands and output → gotchas → why it works (mental model) → alternatives → next step |
| **Interactive / visual explainer** | Josh Comeau "Interactive Guide to Flexbox", samwho "Load Balancing", javascript.info "Event loop" | Start from the simplest possible case with concrete numbers → add one complication per section → show what breaks → name the better approach → playground or recap |
| **Concept explainer** | Cloudflare "What is a VPN", Julia Evans "How HEAD works in git", Fly "SQLite Internals" | Plain definition or a reason it's confusing → mental model or analogy that maps exactly → decode a real artifact (hex dump, tool output) line by line → edge cases |
| **Engineering deep dive / war story** | Discord "Switching from Go to Rust", GitHub "Sharded rate limiter in Redis", Figma "Multiplayer", Cloudflare "Pingora", Vercel "Turborepo Go to Rust" | Product context ("we'll start with some product context") → the problem with numbers → what we tried that failed, in order, often with the wrong guess as a heading (Cloudflare "Blame the network") → the approach and why → implementation details → rollout, bugs found, fixes → results with numbers and graphs → caveats → hiring or next post |
| **Implementation walkthrough** | brandur "Idempotency Keys in Postgres", Stripe "Idempotency" | Concept → a running example app threaded through every section ("Rocket Rides") → schema and code → failure cases → background processes → complications |
| **Opinion / essay** | Adam Wathan "CSS Utility Classes and Separation of Concerns", matklad "ARCHITECTURE.md", Martin Fowler "Microservices" | Clear recommendation or a personal journey up front → anticipate the reader's reaction → phases or arguments with code → name the idea → strongest counterargument → where to start |
| **Mistakes / tips list** | Kent C. Dodds "Common mistakes with React Testing Library", Julia Evans "Popular git config options" | Why the author is qualified and why the list exists → items with severity or a one-line "Advice:" → code for each → "that's all" |
| **Comparison (X vs Y)** | Atlassian merge vs rebase, freeCodeCamp Docker vs VM | Conceptual split → how each works → when to use each → named rule → summary table → verdict |

## 3. Openings that work on developers

Every studied post told the reader within three sentences what they would get or why it matters. None opened with a history lesson or "In today's fast-paced world". The moves, with real examples:

- **Short version first.** "These days, I recommend using uv to manage Python projects, packages, and virtual environments." (tiangolo). Then: "Still, it is useful to understand what virtual environments are and how they work underneath."
- **Strong recommendation with a qualifier.** "If you maintain an open-source project in the range of 10k-200k lines of code, I strongly encourage you to add an ARCHITECTURE document" (matklad).
- **Universal truth, then the stake.** "Networks are unreliable." (Stripe). Three words, then the consequence for API design.
- **The confusion is the hook.** Julia Evans opened with a 1,700-vote poll showing people weren't sure how HEAD works; Comeau: "I remember running into demos like this and being completely baffled."
- **Name the reputation, then contradict it.** "git rebase has a reputation for being magical Git hocus pocus... but it can actually make life much easier" (Atlassian).
- **Second-person scene.** "You wrote a few components with Hooks. Maybe even a small app. You're mostly satisfied." (Dan Abramov), then the moment it breaks.
- **Authority as motivation, for a mistakes post.** "I created React Testing Library because I wasn't satisfied with..." then "I still see blog posts and tests written following these suboptimal patterns" (Kent C. Dodds).
- **Engineering post: the headline result.** "a new HTTP proxy we've built in-house using Rust that serves over 1 trillion requests a day... requiring only a third of the CPU and memory" (Cloudflare). Or the plain lesson: "In the end, it worked out great, but we learned some lessons along the way." (GitHub).
- **Simplest concrete case.** "Let's start at the beginning: a single load balancer sending requests to a single server. I'm going to send the server 1 request per second, and each request takes the server half a second to process." (samwho).

For long posts, add a TL;DR or "short version" that answers the reader's literal question, so skimmers leave satisfied and the long version serves depth.

## 4. Structure and headings

- **Mental model before syntax.** "Conceptual overview", "Mental model", "Synchronization, not lifecycle" sections come before the API. Explain what the computer is doing, then the commands.
- **Build up one complication at a time.** Explainers start with a toy case and add one twist per section ("When round robin doesn't cut it", "Improving on round robin", "Optimizing for latency").
- **Name gotchas out loud** in their own heading: "The minimum size gotcha", "Why is my query not using an index?", "Passing an empty callback to waitFor".
- **Narrative headings for war stories:** "The problem", "The proposed solution", "The release", "The bugs", "Fix 1: ...", "Fix 2: ...". "So why 2 minute spikes?" as a heading is fine.
- **Headings as conclusions or advice** for opinion posts: "Separation of concerns is a straw man", "You should still create components", "...but build them using utilities first".
- **Keyword in headings:** corporate tutorial sites put the exact query in several question H2s; personal and engineering blogs mostly don't. For an SEO tutorial, use the keyword in the H1 and one or two H2s, and write the rest for the reader.
- **Footnotes and asides** for versions and side caveats ("[1] Go version 1.9.2. We tried versions 1.8, 1.9, and 1.10 without any improvement.").
- **Severity or scope labels** help lists: Kent C. Dodds tagged each mistake low/medium/high importance and defined what "low" means ("mostly just my opinion, feel free to ignore").

## 5. Code, commands, and artifacts

- A code block, diagram, table, or demo roughly every 100 to 300 words in tutorials and explainers. Deep dives and essays can go longer between them.
- **Code first, then explain it**, or **one sentence of setup, code, then what happened**. Keep the explanation next to the code, not three paragraphs later.
- **Show real output** (terminal output, EXPLAIN plans, error messages, hex dumps) and decode it line by line.
- **Work the math in the open**: "(7*2) + 13 which is 27, or 0x1b in hex" (Fly). Readers trust arithmetic they can follow.
- **Thread one running example** through the whole post (brandur's Rocket Rides app, Fly's sandwich database, Abramov's ExpensiveTree). It beats a new toy example in every section.
- **Comment the key line** inside code: `/* This is the key property: */`.
- **Pin versions and dates** where behavior changes: "as of how git works right now in 2024", "Old Redis versions didn't allow TIME in Lua scripts, but Redis 5+ does."
- Every command and snippet must be correct for the stated version. If you can run it, run it. If you can't, say which version it targets and list it in the editor notes for the author to test.

## 6. Voice and wording

Measured across the corpus (section 11), dev writers sound like a knowledgeable colleague explaining something at a whiteboard.

- **"We" walks the reader through** ("Now that we've chunked our data into pages, we can..."). **"I" carries opinions and experience** ("I think I prefer push.autoSetupRemote", "Once this clicked for me"). **"You" gives instructions.** Engineering blogs are "we" for the team.
- **"Let's" is normal** in tutorials ("Let's look at each property", "Let's run the simulations again"). "Let's dive in" is not.
- **Questions the reader would ask, then the answer**: "How could that be? It turns out, it was because we were not allocating memory quickly enough..." (Discord). "But — now what? ... How do we get all the data associated with that key?" (Frontend Masters).
- **Plain causal language**: "So", "Thus", "That means", "As a result", "It turns out". Few "However"s and almost no "Additionally"/"Furthermore".
- **Parentheticals carry precision and personality**: "(effectively doubling our storage footprint, but OK)", "(no pun intended)", "(though you do need to push first to set up tracking)".
- **Analogies that map exactly**, stated once: "those heap pointers correspond to the page number beside each index entry".
- **Short declarative payoff after an explanation**: "And as a result, `<ExpensiveTree />` doesn't re-render."
- **Calibrated hedges with reasons**: "I believe the only thing to be careful of is...", "Depending on your use-case, this might be a worthwhile trade-off", "I don't think we're quite there yet and this is why it's not baked in".
- **Humor is light and situational**: "I'll admit it, I'm a SQLite shill", "a task to which I will leave you now", "reduced our support load (eventually 😉)". Emoji and exclamation marks appear in personal blogs (Comeau, tiangolo, Dodds) and not in corporate engineering posts. Follow the author.

## 7. Proof, numbers, and honesty

- **Numbers for everything**: request rates, p95/p99 latency, CPU and memory, cost, lines of code, versions, dates. "Go will force a garbage collection run every 2 minutes at minimum." Graphs before and after.
- **Show what failed before what worked.** "Unfortunately, no matter how we configured the GC percent nothing changed." "But it turns out, my implementation caused the 'wobble' described above." Admitting the author's own bug is the strongest trust signal in engineering posts.
- **State trade-offs you accepted**: "the cost of doing that is slightly higher 95th and 99th percentile latencies".
- **Disclaim overreach**: "To be clear, we don't think you should rewrite everything in rust just because."
- **State scope and assumptions**: "This assumes...", "There are other types of indexes beside B Tree, but B Tree indexes are the most common, which is why they'll be the exclusive focus of this post."
- **Credit sources and people**: link the spec, the docs, the issue, the paper, the colleague's demo that inspired it.
- **Invite corrections**: "Let me know on Mastodon if you see a mistake and I'll try to fix it." Julia Evans and brandur both do this.
- Never invent benchmarks, incident details, latency numbers, or "we" experiences. For a company engineering post, every number must come from the user. If one is missing, ask; if you can't ask, leave the claim out of the body (don't leave a `[p99?]` placeholder in the published text) and list the question in the editor notes.

## 8. Endings

What the studied posts did:

- **The moral in two sentences**, then a nod to what's next: "This is not a new idea. It's a natural consequence of React composition model." (Abramov).
- **The final warning or rule** restated as advice: "And never, ever forgetting about the fact that, when scanning an index, you may still need to visit the heap".
- **Honest status**: "After working out the issues described in this post, the new rate limiter has worked great." plus what's next.
- **Series hook**: "I'll be writing more on SQLite internals in future posts, from rollback journals to write-ahead logs."
- **Corrections invite, or "that's all!"** for personal blogs.
- **Hiring line or product link** for company blogs, one sentence, at the very end.
- A summary table or a "Choose X if / choose Y if" for comparisons, and only there.
- An open question the author still has, or a limitation they know about.

Avoid a generic "Conclusion" that repeats the headings, a "Should you do this?" section, and "Happy coding!". See `voice-and-craft.md` section 10 for the full range of endings; pick by what the post leaves the reader with, and don't end two posts in a row the same way.

## 9. SEO for dev content

- Dev queries split into **reference intent** (the answer, fast: "postgres partial index", "git undo last commit") and **understanding intent** ("how the event loop works"). For reference intent, put the command or answer in the first 100 words and a copyable code block near the top.
- Title patterns that rank: `How to [task] in [tool/version]`, `[Concept] explained`, `[A] vs [B]: [the deciding difference]`, `Common mistakes with [library]`, `How we [did X] with [Y]`, `Why [team] is switching from [A] to [B]`, `An interactive guide to [concept]`, `[Thing] internals: [part]`.
- Put the version in the title when the answer depends on it (Ubuntu 24.04, React 19, Python 3.13).
- Corporate dev pages win on exact-match question H2s and FAQ; personal and engineering blogs win on links and depth. Pick the approach that fits the user's site, and say which in the editor notes.
- Link primary sources generously: official docs, RFCs, source code lines, issue threads.
- Schema: `TechArticle` or `BlogPosting`; `HowTo` for step tutorials.

## 10. Dev-specific tells to remove

On top of `ai-tells.md`:

- "In this article, you'll learn..." followed by a bullet list of every H2. One sentence of scope is enough.
- Symmetric "Pros / Cons" lists of abstract nouns ("Scalability", "Flexibility") with no numbers.
- Vague magnitudes: "significantly faster", "a few gigabytes or even terabytes". Give the number or drop the claim.
- Code that is plausible but unverified; placeholder names like `foo` in a production-story post.
- "Robust", "seamless", "leverage", "powerful" as filler adjectives. Technical uses of "robust" are fine.
- Every section ending with "This ensures..." or "This allows developers to...".
- A closing "Conclusion" that recaps, or a "Happy coding!" sign-off.
- Generic "Best practices" sections not tied to a failure the post described.

## 11. Measured texture of the corpus

From 40 human dev posts (the 24 in the source list plus 16 read for the texture pass: Cloudflare's latency spike and 2019 outage posts, GitHub's Oct 21 analysis, GitLab's database postmortem, brandur on Postgres queues, Haki Benita on unused indexes, Harry Roberts on Cache-Control, Increment on React tests, Ben Johnson on Litestream, Mitchell Hashimoto on contributing, Dan Luu on postmortems, Tailscale on NAT traversal, Spolsky on rewrites, Figma and Discord on databases, Julia Evans' DNS resolver), measured with this skill's checker and a feature counter (per 1,000 words). Use as a sanity range, not a target. The right column compares five posts this skill wrote that a blind reviewer correctly identified as AI.

| Feature | Range across posts | Notes |
|---|---|---|
| Sentence-length CV | 0.43 to 0.75 (median about 0.55) | Below 0.40 reads mechanical |
| Mean sentence length | 12 to 22 words | Personal blogs shorter, essays longer |
| "Let's" | 0 to 5.6 | Normal in tutorials |
| Questions | 0 to 9 | Higher in essays and explainers |
| Parentheticals | 1 to 12 | Most posts use several |
| "However/additionally/furthermore" | 0 to 2.9 | Rare in the best posts |
| Stock AI words | 0 to 4 per post | Mostly technical "robust" |
| Em dashes | median about 1 per 1,000 words; most posts 0 to 3, a few 8 to 12 | Skill's flagged posts: 0. Use them at a human rate |
| Exclamation marks | median about 1 per 1,000 words; 0 to 7 | Skill's flagged posts: 0. Corporate posts use few, personal blogs more |
| One-sentence paragraphs | about 30 to 45% of paragraphs (range 6 to 85%) | Skill's flagged posts: 25 to 39% |
| Paragraph-length variation (CV) | median about 0.7 | Skill's flagged posts: 0.53 to 0.62, too even |
| Sentences of 4 words or fewer | about 10% | Skill's flagged posts: 3 to 5% |
| Signposting ("below", "this post covers", "two notes") | about 1 per 1,000 words | Skill's flagged posts: up to 3.5 |
