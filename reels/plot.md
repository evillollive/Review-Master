# Plot Reel

A full story analysis of a film, book or series: characters, structure, ending, themes, production, the source and how the adaptation differs, reception, and what an adapter has to work with. Researched from sources, written by one agent, checked by another.

Contents: Needs · 1 Inputs · 2 Sources · 3 Write · 4 Review and fix · 5 Hand off · Batch mode · Find kin

## Needs

No video tools. Web search and page reading, and Python for `lint_plot.py`. The Captions Reel and the Analysis Reel are used only when a video review or a copy of the work is part of the sources.

## 1. Inputs

Ask only for what is missing:

1. **The title.**
2. **Which version**, when there are several: the novel, the film, a remake, a series. Say which one you chose when only one is well known.
3. **What the user has:** a copy of the work, a subtitle or dialogue transcript link, video reviews, notes.
4. **Where to save:** the folder the user names, otherwise `plot_folder` from `defaults.py --show`, otherwise ask, and offer to save the answer as `plot_folder`.

## 2. Sources

Gather in this order, and use each kind that exists:

1. **A full dialogue source:** a subtitle or transcript site with the complete dialogue. It settles who says what and in which order.
2. **A scene-by-scene account.** Academic essays and long critical readings proved better than plot synopses.
3. **Reference pages:** Wikipedia, AFI Catalog, TCM, BFI, Criterion, for credits, dates and production history.
4. **Critical essays and reviews, old and new:** reviews from the release, later reassessments, interviews with the makers.
5. **Video reviews and essays,** through the Captions Reel. If YouTube blocks the download from a cloud machine and the agent can use a browser, read the transcript from the video page instead.
6. **The work itself,** through the Analysis Reel, if the user has a copy.

Note for each source whether you read it in full. Check that sources are independent before counting them as support (`references/plot-review.md`, writer step 2).

## 3. Write

The writer follows `references/plot-template.md` for structure and rules, and the writer brief and error checklist in `references/plot-review.md`. Run the writer as its own agent where the environment can start one (a subagent or a parallel task), so the reviewer is independent of it. Name the draft `Plot_Reel_<Title>.md` in a working folder.

Before handing over, the writer runs:

```bash
python3 "${SKILL_DIR}/scripts/lint_plot.py" "<working folder>/Plot_Reel_<Title>.md"
```

and fixes every ERROR. Warnings are judgment calls: a long word count, or a source that seems to supply two quotes, is fixed or explained.

## 4. Review and fix

Run the reviewer, the fixes and the second check exactly as `references/plot-review.md` describes:

1. An independent reviewer agent checks at least 25 claims against the sources, plus quotes, close paraphrase, style and structure, and writes numbered ERROR / FIX / SUGGEST findings.
2. The writer fixes every finding and keeps a change log.
3. A second check confirms the fixes landed and `lint_plot.py` passes.

Where no second agent can run, the same model reviews in a separate pass. Say which way the review ran when you deliver.

## 5. Hand off

Move the final analysis to the save folder and hand it to the Output Reel with: the word count, the number of sources, the review counts (for example "first draft: 17 ERROR, 21 FIX, 12 SUGGEST; all fixed; second check clean") and the working files (review, change log, drafts) for cleanup. Markdown is this reel's default format.

## Batch mode

For several titles, run one writer and one reviewer per title, in parallel where the environment allows. Each title goes through every step on its own; one title's sources are never cited in another's analysis. Report progress per title, and hand all of them to the Output Reel together, which can offer to combine them.

## Find kin

Given several finished analyses (a folder, or the ones just written):

1. Read them and name the themes, structures and character types they share, each in a sentence, pointing at the analyses that show it.
2. Suggest related works that share those themes: films, novels or series, with the year and maker, each with a two to three sentence summary of the premise and the link to the analyses. Prefer works the archive does not already cover. Do not suggest more than the user asked for (eight by default).
3. Ask which to analyze. The chosen works go back to step 1 as new Plot Reel runs, in batch mode when there are several.

Find kin writes no file unless the user asks; the suggestions are the answer, and the footer follows them.
