# AI tells: the editing checklist

Use this in step 5, after the draft exists. Sections A to E catch phrase-level tells that a checker can find. Section F catches the tells a careful human reader still finds in a lint-clean draft; it comes from a blind review in which an expert editor correctly picked out every post this skill had written, at 70 to 85% confidence, while the posts scored as high on quality as the human ones. Section F matters more than A to E now. Read the whole draft once and mark every pattern, then rewrite. Patterns in section A justify an edit on one sighting; patterns marked *weak alone* need company before you act.

Condensed from the humanizer skill (blader/humanizer, MIT, built on Wikipedia's "Signs of AI writing"), clean-user-facing-text (MIT), and patterns observed in the 87 ranking articles studied for this skill. Install the humanizer skill if you want the full catalogue with more examples.

## Why AI prose sounds the way it does

A model picks whatever fits the widest range of readers, so its choices are safe and even. A person writes for one reader about one subject, so their choices are uneven and specific. Every tell below is a form of the safe default. Fixing tells one phrase at a time doesn't work; rewrite the sentence around its actual claim.

## A. Staging instead of stating (act on one sighting)

1. **Not X but Y.** "It's not just a recipe, it's a ritual." "This isn't about willpower. It's about systems." The negative half names something nobody claimed. State the positive claim. Keep a contrast only when the reader really holds the belief you're correcting, and then name the belief ("Most guides tell you to stretch first. Skip it.").
2. **One-line closers that restate.** "That's the real win." "Let that sink in." "And that changes everything." A row of fragments ("No fluff. No filler. Just results."). Cut the closer, or replace it with a new fact or consequence. Top posts do use one-line paragraphs, but theirs add something ("That's customer churn." names the concept the story just showed). A related tell is the **dramatic reveal**: a setup followed by a short verdict sentence that announces what the next paragraph will say ("That seemed like the obvious fix. It was the mistake.", "It feels too slow at first. That's the point.", "So the win isn't the lookup. It's everything around it."). Humans do this about once per post and use it to land a claim or a joke ("They didn't do it on purpose, now, did they? Well, yes. They did."). More than one per post reads as staging.
3. **Sayings that sound deep.** "At its core", "the real question is", "X is the currency of Y", "consistency is the language of progress". Replace with the specific claim.
4. **Staged run-ups.** "Let's dive in", "Here's the thing", "Here's what you need to know", "Without further ado", "The truth is", standalone "Honestly?", "Spoiler:", "Buckle up", "That's where X comes in", "the hard part is". Delete the run-up and make the point.
5. **Arguing with no one.** "Don't get me wrong", "To be clear", "I'm not saying", "You might think... but". Remove unless a real reader objection is being answered in full.

## B. Rhythm by rule

6. **Forced triads.** "Faster, smarter, and more efficient." Three examples where one strong one would do. Keep three only when there are three real things.
7. **Em dashes everywhere.** The tell is density, not presence. Across 40 measured human dev posts the median is about 1 dash per 1,000 words, most posts have between 0 and 3, and a few personal writers reach 8 to 12. Zero dashes across a whole post is itself unusual, and the blind reviewer listed "zero dashes, zero exclamation marks" among the tells of the AI posts. So: use a dash where a person would (an aside, an interruption, a hard turn), at most about 3 per 1,000 words, never two in one paragraph, and never as a substitute for every comma. If the author's sample uses more or none, match it. Leave hyphens in compound words and anything in code.
8. **Uniform sentence length.** Paragraph after paragraph of 15 to 22 word sentences. Mix a 6-word sentence with a 30-word one. The checker reports the coefficient of variation; below about 0.45 reads mechanical.
9. **Symmetric sections.** Every H2 with exactly three H3s, every list item the same length, every section ending with a summary line. Let sections be as long as their content.
10. **Repeated sentence openings**, and stacked hedges ("could potentially", "may possibly"; *weak alone*). Also empty intensifiers: really, truly, incredibly, absolutely, extremely, significantly, ultimately, undoubtedly, obviously (*weak alone*; cut the ones that carry no meaning).
10a. **Hyphenated pairs after the noun** (*weak alone*). Keep the hyphen before a noun ("a high-quality report") and drop it after ("the report is high quality", "the process is well documented"). Dictionary compounds (third-party, cross-functional) keep it everywhere.
10b. **Passive voice and missing subjects** (*weak alone*). "No configuration file needed. The results are preserved automatically." Say who acts: "You don't need a config file. The tool saves the results."
10c. **Formula sentences.** "By understanding X, you can Y", "Imagine a world where...", "Think of X as [an elaborate metaphor]", "This begs the question". State the claim; keep an analogy only if it maps exactly.

## C. Inflation and borrowed authority

11. **Stock AI vocabulary.** delve, tapestry, testament, underscore, pivotal, crucial, intricate, meticulous, showcase, vibrant, bolster, garner, seamless, multifaceted, myriad, leverage, harness, empower, elevate, unlock, unleash, game-changer, realm, embark, navigate (figurative), landscape (figurative), robust (figurative), foster, holistic, transformative, ever-evolving, cutting-edge. Also utilize, facilitate, streamline, unveil, endeavor, ascertain, elucidate, groundbreaking, notwithstanding, and the phrases "In today's fast-paced world", "in the digital age", "in an era of", "in the realm of", "that being said", "with that in mind", "to put it simply", "in essence", "all things considered", "in the final analysis", "it's important to note", "it's worth noting", "plays a crucial role". Words like comprehensive, enhance, innovative, nuanced, and vital are fine once; a tell when they pile up.
11a. **Avoiding is, are, and has.** "serves as", "stands as", "functions as", "represents a", "boasts", "features", "offers" where "is" or "has" would do. "Gallery 825 serves as the exhibition space... and boasts 3,000 square feet" becomes "Gallery 825 is the exhibition space... It has 3,000 square feet."
11b. **Vague association.** "associated with", "in connection with", "linked to", "tied to" when you know the actual relationship. Name it ("founded and runs", "caused"). Keep the vague word only when the relationship really is unknown.
12. **Inflated significance.** "marks a pivotal moment", "a testament to", "reflects a broader shift", "the future looks bright", "exciting times ahead". Keep the fact, drop the significance.
13. **Sales language** for places, products, and food: nestled, breathtaking, must-visit, hidden gem, stunning, rich (figurative), renowned, mouthwatering, elevate your. Describe what the thing is and what it's like.
14. **Vague authority.** "Experts say", "studies show", "research suggests", "many people find". Name the study (who, year, design, size) or the person, or cut the claim. This one matters doubly for SEO and AI citations.
15. **Shallow -ing tails.** "..., highlighting the importance of X", "..., ensuring a smooth experience". Cut or turn into a real clause with a real claim.
16. **Generic sections.** "Why X is important", "Benefits of X" made of abstract nouns ("Enhanced productivity", "Improved efficiency"), "Challenges and future outlook". Keep only if each item is concrete.

## D. Formatting by rule

17. **Bold as decoration.** Bolding terms in running prose for no reason ("blends **OKRs**, **KPIs**, and the **Business Model Canvas**"). Bold only what a scanner must not miss, a few times per post. **Bold label on every bullet.** "- **Speed:** It's fast." Fine for a scannable reference list of named options; a tell when every list in the post does it. Turn labels into prose when they carry no information.
18. **Title Case Headings and emoji headings.** Use sentence case for H2/H3 (keep proper nouns). No emoji or arrows as decoration in headings.
19. **Curly quotes** where the target format uses straight ones (*weak alone*). **Horizontal rules** between every section.
20. **Heading repeated in the first sentence.** "## Why sleep matters / Sleep matters." Start with the content.

## E. Leftovers and blog clichés

21. **Chatbot residue.** "Great question", "I hope this helps", "Let me know if you'd like", "Certainly!", "Happy baking!" sign-offs. Delete.
22. **Throat-clearing intros.** "In this article, we will explore...", "Whether you're a beginner or a pro...", "X can be daunting", "If you've ever wondered...". Open with the answer, a number, a scene, or the reader's precise situation instead.
23. **Recap conclusions.** "In conclusion", "To sum up", "Final thoughts" that restate the post; "So there you have it"; "Ready to take your X to the next level?"; "Your journey starts today". End on the last useful instruction, a verdict, or a real next step.
24. **Knowledge-limit disclaimers.** "As of my last update", "while specific details are limited". State what's known, or cut.
25. **Writing about the post (signposting).** "This guide is organized into three sections", "the table below compares", "Both are below, with real numbers", "this post covers both halves of that sentence", "Two notes on reading that table", "That part is below too", "More on that in a minute". The blind reviewer flagged these in four of five posts. Human dev posts signpost about once per 1,000 words, usually with "Let's look at" in tutorials. Keep a scope statement only when it changes what the reader should expect ("This assumes you already have Git installed"), and let headings do the navigating.
26. **Number mismatches.** Title promises 15 tips, body delivers 12; a figure in one section contradicts another. Count before publishing.

## F. Tells a careful reader finds in a lint-clean draft

These come from the blind review. Each one is a habit of tidy, risk-free writing. A person writing about something they did leaves loose ends, takes sides, and spends words unevenly.

27. **Credibility stamps instead of lived detail.** "Every rule below is checked against RFC 9111", "run with curl 8.23 on 12 December 2026", "I'm an RRCA-certified coach, and I work with about 40 runners" as the thesis of the opening paragraph. A human states credentials in passing and moves on, or lets the detail prove it ("my first contribution to Zig was a three-line change that took four or five hours over two evenings"). Cite sources inline where the claim is, with a link, instead of a blanket guarantee.
28. **The stock ending.** A "Should you do this?" section with "Probably, if... / Probably not, if...", a closing summary table, a checklist that repeats the headings. Human posts end in many different ways (see `voice-and-craft.md` section 10). If the post has a reference table, it belongs where the reader needs it, not as the sign-off.
29. **Raising a doubt and not answering it.** "This is the number people will question first", followed by nothing. If you can't answer it, don't raise it; put the question in the editor notes for the author.
30. **One anecdote, told twice.** The same story in the intro and again later with nothing new. Tell it once, where it proves the most, with every detail you have.
31. **Disclaimed examples.** "This is a simplified sketch, not a file from our repo." One such line is honest; two read as nervous. Prefer a real excerpt from the author, or present the example as an example ("A test like this one") without apology.
32. **Uniform polish.** Every section the same length, every paragraph 2 to 4 sentences, no aside, no joke, no admission, no question left open. Human posts spend words unevenly: one section runs long because it was the hard part, another is two sentences. Let the hard part be long.
33. **Hedged neutrality.** Nothing an expert would push back on. Every human post the reviewer rated highly had at least one claim a peer could argue with ("Write tests. Not too many. Mostly integration.", "the single worst strategic mistake any software company can make"). Make one real claim and defend it.
34. **No investigation.** Incident and migration posts that jump from symptom to fix. Human engineering posts walk through the wrong guesses in order, often with the wrong guess as a heading (Cloudflare: "Blame the network"), then the evidence that killed it, then the next guess. Without that sequence from the author, don't fake it: narrow the post to what you do know.
35. **Internal inconsistency that running it would catch.** A query plan naming an index the post never creates; a schema that can't represent a state the text describes. Run the code, or at least trace every name in every output back to where it was defined.

## When not to act

Leave a watched word or pattern alone inside a quotation, a title, a product or proper name, or a sentence that discusses the phrase instead of using it. Act on a *weak alone* pattern only when other tells sit near it. A post published before late 2022 is not AI-written; when refreshing one, fix facts and keep its voice, quirks included. And never "fix" a tell by injecting voice the author doesn't have: no fake first person, invented specifics, forced contrarian takes, or performed candor ("I'll be honest with you"). A plainer sentence beats a fake personal one.

## What to keep

These are what make prose sound like a person. Don't sand them off.

- Specific, slightly odd details ("the bass player's ticket sales in Cleveland", "my 2014 MacBook fan sounds like a hair dryer").
- Admitted mistakes, low numbers, and mixed feelings ("111 emails, 19 links", "I still don't fully trust this").
- Real opinions with reasons, including telling some readers to skip the advice.
- Asides and parentheticals that add information or personality.
- Informal register where the author writes that way: contractions, a joke, a mild swear if their sample has one.
- One-line paragraphs that carry a new fact or a turn.
- A small joke that comes out of the subject itself: "That's micro, with a μ." (Ben Johnson, on SQLite query latency), "Cache rules everything." (Harry Roberts), "Time to send in The Wolf." (Cloudflare). One or two per post, never forced.
- Self-deprecation and admitted limits: "my own caching strategy is so sub-par that I'm not even going to go into it" (Harry Roberts), "probably there are other bugs ... that I don't know about" (Julia Evans).
- An open question at the end: "One question I still have is..." (Julia Evans), "Do my impressions generalize?" (Dan Luu).
- Dashes and the odd exclamation mark at human rates (see 7).

## The final read

After the tells are gone, read the post as the target reader would, top to bottom. Two questions: where would they skim, and where would they stop trusting it? Cut or fix both. Then check that every fact, number, name, and quote survived the edit unchanged.
