# Plot Reel: writer brief, reviewer brief and error checklist

The Plot Reel writes with one agent and checks with another. Give the writer the brief and the checklist before it starts; give the reviewer its brief, the draft and the sources. The checklist grows: add each new kind of mistake a reviewer finds.

## Writer brief

Give the writer: the title and version, the user's materials, the save folder, `plot-template.md`, the error checklist below, and these instructions.

1. Research in the source order in `reels/plot.md`, reading pages as "Reading the pages" there describes. Keep a source list as you go, saved as `SOURCES.md` beside the draft under a heading that names the title: one row per source with number, author (or "unsigned" only after checking the byline line), title, publication, date, access date, URL, and whether you read it in full or only through a summary, and any part of the page you could not reach (a credits tab, a second page). Below the table, list pages consulted but not cited, pages that failed to load, and which sources copy or summarize which.
2. Before writing, check independence: a page that copies another (a synopsis site that rewords Wikipedia, programme notes that reprint a review) is one source, not two. Cite the original; cite the copy only for what it adds, and say so in the method note.
3. Draft to the template. Cite as you write, from the page itself, not from memory of it.
4. Run `python3 "${SKILL_DIR}/scripts/lint_plot.py" <draft>` and fix every ERROR before handing over.
5. Reread the draft once against your notes (`reels/plot.md`, step 3), then hand over the draft and the source list.

## Error checklist

Mistakes found in the first reviewed draft (17 ERROR, 21 FIX, 12 SUGGEST on 50 findings) and in a batch of seven reviewed drafts that followed. Check each before handing over.

**Sources and citations**
- **A misreading treated as a conflict in the sources.** Before writing "sources disagree", reread both. Two places that do not contradict each other (an Alpine village and a studio flat) are not a conflict.
- **A copied source counted as independent support.** See writer step 2.
- **A source cited for something it does not say.** It shows the arrest but gives no reason; it reviews the novel, not the film; it says "part of the reason", not "mainly".
- **Two sources merged into a claim neither makes.** "Five earlier films" from one and "all in black and white" from another is a new claim.
- **A critic's words given to the wrong person.** When a critic quotes someone, the point belongs to the person quoted. When a reviewer calls a film an homage, that is the reviewer, not the director.
- **Wording made softer or stronger than the source.** "More than a little mean-spirited" is not "somewhat"; "pure happiness" is not "perfect".
- **Spans, dates and sequences the source does not give.** "For twenty years", "at once", "on the eve of": check each against the page.
- **Tentative claims presented as certain.** If the source says "probably" or explains it is an assumption, keep the hedge.
- **The opposite of what the source says.** Reread every "X compares A to B" to confirm it is a comparison and not a contrast.
- **The wrong person acting or speaking in a scene.** The beat is right but a different character says it, does it, or hears it. Check who does what, to whom, and where; count events (one killing, not two).
- **Passive wording given a named agent.** "He was thrown from the train" does not say who threw him.
- **A synopsis source used as the default citation** for details it does not contain. Each detail needs the source that has it.
- **A citation dropped onto a sentence another source supports.** A figure or a scene from source A cited to source B.
- **Two synopses run together** where they disagree about the same beat. Pick one and cite it, or list the disagreement.
- **A reputation reported by a source turned into that critic's verdict.** "Still considered a classic" is not "Fuller calls it a classic".
- **A headline, an interviewer's question or narration, or a blogger's own narration given to the person interviewed or quoted.** An anecdote belongs to the person who recalled it, via the critic who reports it.
- **A critic's uncertain memory or hedge turned into fact.** "Am I right that I saw it at a drive-in?" is not a drive-in viewing. A dialogue hedge ("I must have struck her") is not narrated fact.
- **A maker's or critic's timing ignored.** A remark made ten years earlier is not a present view; a critic who wrote before a poll is not reacting to it.
- **A critic's aside about something else quoted as a claim about the work**, or a critic's image moved to a different point in their argument.
- **A familiar description of a scene credited to a source that describes it differently.**
- **The wrong identity for a page or excerpt.** Check who is speaking and when (an interview excerpt can be from a different interviewer and year than the famous one).
- **"No source names X" without checking every source**, including every tab of a multi-tab page (credits tabs), sidebars such as a cast block, and the same authors' other papers. Summary tools and page-text tools miss these; search the whole page.
- **A byline or date called missing when the page has one.** Summary tools drop them; check the byline line on the page. Take a byline from the article, not a related-articles box.
- **An actor's name read as a character's name**, for example "a judge (Paul Everton)".
- **Screenplay-draft beats stated as on-screen fact.** A draft is cited for what was written.
- **A summary-tool result thrown out as garbled without checking.** Check it against the page or a second source first.
- **Dead or redirecting URLs.** Open each Works cited link before handing over.
- **A source list that belongs to another title.** Check that `SOURCES.md` names the title and matches Works cited.

**Content**
- **Character names that vary between sources.** Use the credits; list the variants under Open questions, but not a one-letter typo in one source given an invented reason.
- **False Open questions.** Each must be a real disagreement between sources on a fact. Not one: a misreading; one source's plain error or slip when the others agree; one source's silence; a figure of speech; two different events read as conflicting dates (a preview and a premiere, second-unit and principal shooting); a critic's claim the film itself settles; a point the draft itself calls compatible. A settled fact (an award) is checked against a primary list, not left hedged.
- **"Thin or missing" claims that a cited source fills.**
- **Comparison rows that invent differences.** Check that the source does not share the trait before listing it as a change.
- **Box office by euphemism:** "a major commercial success", "the studio's biggest hit", "hugely profitable" are box office claims.
- **Missing supporting cast and minor characters** (police, family, witnesses), including credited roles the synopses never mention.
- **Unsupported claims about influence or comparison** ("has been compared to it ever since"). Cite who made the comparison.
- **Self-contradiction between sections**, for example two different places where the motive is revealed.
- **Dialogue quoted without a source**, or a document that says it quotes no dialogue and then does.

**Style**
- **Close paraphrase.** A sentence that keeps the source's structure with a few words swapped is a quote without quotation marks. Rewrite it in your own structure, or quote it if that source's quote slot is free.
- **Kicker lines, triplets, "it wasn't X, it was Y", meta lines**: see `plot-template.md`.
- **The same fact in several sections.**

## Reviewer brief

The reviewer is a separate agent from the writer, on the strongest model the environment offers (for example Opus), with no access to the writer's reasoning. Give it the draft, the source list, `plot-template.md` and this file. Its instructions:

1. Check at least 25 factual claims against the sources themselves: open the page and find the sentence. Spread the checks across every section and across sources. Where a page cannot be read in full and only a summary tool reaches it, say so, and treat a quote as confirmed only when the tool returns the exact string.
2. Check every direct quote: verbatim, under 15 words, one per source.
3. Look for close paraphrase of the sources you read.
4. Check the style rules and the template's structure. Run `lint_plot.py` and include its errors.
5. Compare depth with a finished analysis in the same folder, if one exists: missing cast, missing production detail, thin sections.
6. Write numbered findings, grouped (plot and source facts; misattributions; quotes and paraphrase; style; structure and depth). Each finding has a label, the text, the problem with evidence from the source, and a concrete fix:
   - **ERROR:** wrong, unsupported, or contradicted by the sources.
   - **FIX:** misattributed, overstated, close paraphrase, a style rule broken.
   - **SUGGEST:** missing material that would make the analysis stronger, with its source.
7. Use the reading order in `reels/plot.md` ("Reading the pages"): in testing, reviewers who read pages in full in a browser found errors the writers' summary reads had missed.
8. Open with the method (which sources were read in full, which only through a summary tool, how many claims were checked) and the counts per label. Save as `REVIEW_<Title>.md` in a working folder, not beside the finished analyses.

## Fixes and the second check

1. The writer fixes every ERROR and FIX and applies each SUGGEST it can support, rechecking the source for each one. A reviewer's suggested wording is itself a claim: check it against the page before using it. It may reject a finding only with evidence (for example, the page says something different from what the reviewer quoted).
2. The writer keeps a change log, `CHANGES_<Title>.md`, with one line per finding number: Fixed, Applied, or Rejected with the reason. Note renumbered sources.
3. **Second check:** a reviewer (the same reviewer agent, or a new one) reads the change log and the revised draft and confirms that each fix landed, that no fix introduced a new error, and that `lint_plot.py` passes. It reports anything still open; the writer fixes it.
4. **Fallback:** where no second agent can run, the same model reviews in a separate pass: finish the draft, then start the review fresh from the brief above, reading the sources again rather than relying on memory of drafting.
5. Feed any new kind of mistake into the error checklist above.

The review and change log are working files. The Output Reel offers to clean them up after delivery.
