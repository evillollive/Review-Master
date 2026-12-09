# Plot Reel template and rules

The shape and the rules every Plot Reel analysis follows. `scripts/lint_plot.py` checks the parts a machine can check; the reviewer checks the rest.

## File

- Name: `Plot_Reel_<Title>.md`, the title's words joined by underscores, with letters, digits and underscores only (`Plot_Reel_The_Bride_Wore_Black.md`). Add the year when two works share a title (`Plot_Reel_Laura_1944.md`).
- Markdown. The Output Reel offers Word and PDF.
- About 3,500 to 5,000 words before Works cited.

## Template

Sections in this order, with these exact level-2 headings. Headings are bold, as in `## **The Character Matrix**`.

1. **Title and subtitle.** One level-1 heading, bold, with a subtitle after a colon that names the work and its year: `# **Five Names and a Rifle: A Story, Character and Production Analysis of The Bride Wore Black (1968)**`.
2. **Intro**, two short paragraphs with no heading: what the work is (form, country, year, maker, source), its premise in two or three sentences, and why it matters. No production detail that a later section covers.
3. `## The Character Matrix`
   - One or two sentences on the cast as a group, and which source the names follow when sources differ.
   - A table with exactly these columns: `| Character | Actor | Standing | Key trait | Purpose in the story |`. For a book, put the author's description or "(novel)" in the Actor column. Cells hold one or two concrete items each, each cited.
   - Supporting cast and minor characters in the table or in a sentence after it (family, police, witnesses), even when the sources give them no scene: say so.
   - A level-3 subsection per major character: interpretation only (what critics and the makers say about them). Plot facts belong in Narrative Architecture.
4. `## Narrative Architecture`
   - One paragraph on the shape of the story.
   - An ASCII diagram of the structure in a code block: acts, episodes or threads, with turning points. No quotation marks in the diagram.
   - Then act by act (or episode by episode) in level-3 subsections: what happens, in order, each beat cited.
5. `## The Ending` What happens, then how critics read it, with disagreements side by side.
6. `## Thematic Dimensions` Level-3 subsections, one per theme, each built from what named critics or the makers argue.
7. `## Production` A table (`| Item | Detail |`: director, writers, producers, companies, cinematography, editing, design, costumes, music, shoot dates and places, budget, release dates, running time), then level-3 subsections on origins, key collaborators, the score, and the makers' own verdicts. Never box office, grosses, rentals or admissions.
8. `## The Novel and How the Film Differs` Standard whenever there is a source novel (or play, story, earlier film). A paragraph on the source, then a comparison table (`| Element | Novel (year) | Film (year) |`: protagonist names, targets or key characters, setting, opening, investigator, guilt, ending). Rename the heading for other source forms, for example "The Play and How the Film Differs", but keep it between Production and Reception.
9. `## Reception and Legacy` Release reviews, later reviews, awards, and works it influenced, each attributed by name.
10. `## What an Adapter Has to Work With` Three bold lead-ins, each followed by bullets:
    - `**Strong material**`: what the work and its sources give a new version to build on.
    - `**Thin or missing**`: what the work leaves unexplained or underwritten.
    - `**Open questions in the sources**`: real disagreements between sources, each with both sides cited. A misreading is not a disagreement (see `plot-review.md`).
    This section describes. It makes no adaptation choices: no "a remake should", no casting, no new scenes.
11. `#### Works cited` A one-line method note first when it matters (for example "No copy of the film or dialogue transcript was available"; "Source 17 reprints source 12 and is cited only for its credits"). Then a numbered list: `1. Author, Title, Publication, date if known, accessed <Month D, YYYY>, [URL](URL)`. Cite inline as `[n]`, several as `[1][4]`. Every entry is cited at least once; every `[n]` has an entry.

## Fixed rules

- **No dashes used as dashes:** no em dash, no en dash between words, no hyphen standing in for a dash. Use commas, colons, parentheses, or two sentences. An en dash between numbers (1940–1944) is allowed, but "1940 to 1944" is better.
- **Quotes:** verbatim, under 15 words, at most one direct quote per source. Everything else is paraphrase, in your own sentence structure.
- **Sex and violence:** plain and factual. Say what happens; no euphemism, no relish.
- **Nothing said twice.** Each fact lives in one section. Plot in Narrative Architecture; interpretation in the character and theme sections; production facts in Production.
- **No filler:** no kicker lines ("Both can be true."), no "it wasn't X, it was Y", no triplets of abstractions ("shyness, drink, hope"), no meta lines about the document ("This section sets out..."), no sales adjectives (seminal, masterful, stunning).
- **No adaptation choices.**
- **No box office:** no grosses, rentals, admissions, ticket sales or chart positions. A budget is fine.
- **Attribution:** every opinion carries a name ("Houston argued", "Ebert found"). Facts carry a citation. A critic's point that quotes someone else is attributed to the person quoted, via the critic ("Insdorf, quoted by Bamber").
