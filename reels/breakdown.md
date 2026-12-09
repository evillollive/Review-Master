# Breakdown Reel

How a video was made: structure, coverage, camera, light, editing, graphics and voice, organized by beats, with what to borrow. For one video or several. With several, it also builds a shared **playbook**, a guide for filmmakers on "how we shoot these", illustrated with frames from the set.

Contents: Needs · 1 Breakdown of each video · 2 Playbook from several · 3 Shot types · 4 Propose frames · 5 Write the playbook · 6 Hand off

## Needs

The same tools as the Analysis Reel. Run the setup check in `references/setup.md` first.

## 1. Breakdown of each video

Follow the Analysis Reel (`reels/analysis.md`) steps 1 to 5 to get each video, its contact sheets and its frames, with these changes:

- Breakdowns need more frames than the usual suggestion, because every setup, graphic treatment or change in look wants one: a 3-minute film took about 15. Say so when you ask for the frame count. For a playbook, ask for enough to cover every shot type in every video.
- Prefer one frame per distinct setup or shot type, every graphic treatment, and any change in look. Use `--tiles` to bring those in when the automatic picks miss them.

Write each video's breakdown with the filmmaker breakdown lens in `references/lenses.md`, and write the spec as in Analysis Reel step 7, with `"subtitle": "Filmmaker breakdown"`. For one video, stop here and hand off (step 6).

## 2. Playbook from several

With two or more videos, ask once whether the user also wants a playbook: a guide that says how this kind of video is made, drawn from the set, for a filmmaker making the next one. If the user said "playbook", "how we shoot these", "style guide" or "a guide for filmmakers", that is a yes.

Ask, only if not already clear:

1. **Who it is for** and in whose name it speaks (a team, a channel, a brand, or nobody in particular). Without an answer, write it as a neutral guide.
2. **A house brief or style guide**, if the user has one. If so, read it first and use its own vocabulary for shot types, its production register and its terms. Never invent a brand's terms.

Work from the breakdowns, not from memory: each breakdown says what is in each frame, which is what the playbook needs to propose examples without viewing every image again.

## 3. Shot types

Start from this list, which suits interview, documentary and product videos, then drop the types the set never uses and add any it uses that are missing (a music video, a vlog or a short film will need its own: performance, insert, montage, title sequence). With a house brief, use its list instead.

1. **Talking head with lower third:** a speaker on camera, with a name title on first appearance. Look for frames where the lower third is visible, and for two different kinds of location if the set has them.
2. **Wide or establishing shot:** the speaker in their full environment, not addressing camera. Usually early in each video.
3. **Screen capture or graphic:** a screen, interface, chart or full-frame graphic fills the frame. Prefer frames that show it in use rather than a static title.
4. **Macro or extreme close-up:** the camera very close to a screen, device or object, the subject filling the frame with narrow depth of field.
5. **Two-shot or candid:** two people in one frame, reading as genuine rather than posed. One frame is enough to show it.
6. **Walk-and-talk or b-roll:** environment and motion: walking, hands, objects, places. Prefer the shot most specific to the video's idea over generic coverage.
7. **End card:** the closing frame, with whatever it carries (a title, a logo, a call to action). Two from different videos if they differ.

## 4. Propose frames

For each shot type, propose two example frames, from different videos where possible, chosen from the breakdowns' frame descriptions: the clearest illustration of the type, with a clean composition that a filmmaker seeing it for the first time would understand. Present them as:

> **Talking head with lower third**
> Option A: `video 2, 0:14` (tile 1:6): one sentence from the breakdown on what is in it.
> Option B: `video 4, 0:09` (tile 1:3): one sentence.

Then ask once:

- Do these look right, or should any be swapped?
- Do any shot types not apply to this set?
- Any frames the user spotted and prefers?

Point the user at the contact sheets so they can look for themselves. Wait for the answer before writing the playbook. Then get the confirmed frames with `select_frames.py --tiles` for each video, as in Analysis Reel step 5.

## 5. Write the playbook

Write it as a spec with `"kind": "playbook"`, so its parts need no time ranges. Each part is an entry in `videos` with a `title` and no `source`; each subsection is a section. Use `"frame_layout": "2up"` for sections with two example frames, so Word shows them side by side.

```json
{
  "kind": "playbook",
  "out": "/absolute/path/<name>-playbook.docx",
  "title": "How We Shoot These",
  "subtitle": "A guide for filmmakers, drawn from <n> videos",
  "videos": [
    { "title": "Storytelling", "sections": [ ... ] },
    { "title": "Shot list", "sections": [ ... ] },
    { "title": "Interview style", "sections": [ ... ] },
    { "title": "Length and pattern of narrative", "sections": [ ... ] }
  ]
}
```

The four parts, in this order:

1. **Storytelling.** Three to five principles the set follows, each a section with a short name as its heading (for example "Start in the middle" or "Every cutaway earns its place") and a paragraph of evidence from the breakdowns. Then a section comparing two contrasting openings from the set, with one frame each, captions naming the video and what the choice communicates.
2. **Shot list.** One section per confirmed shot type, in the order of step 3: what the shot is, when to use it, and one practical rule, then the two confirmed frames (one for a two-shot) with captions that name the video.
3. **Interview style.** Sections for setup and background, framing, tone and delivery, and single speaker against two speakers. One pair of frames in the last, showing two speaker setups.
4. **Length and pattern of narrative.** Sections for target length (the set's range and median), opening pattern, rhythm between screen and speaker (the share of time on each, from the breakdowns), and pacing. Give the typical structure as one short paragraph per time range ("0:00 to 0:10: ..."). No frames needed.

Write in direct, explainer prose: second person for instructions ("open on..."), third person for what the videos do. Short declarative sentences, no bullet points inside body text, no dashes used as dashes. Use the real video titles and the names the videos themselves give (speakers, places, products), never placeholders. Where the breakdowns gave little to go on for a shot type, say so when you deliver, so the user can spot-check it.

## 6. Hand off

Hand the Output Reel the breakdown specs, the playbook spec if there is one, the manifests and the save folder. Markdown is the default format. When there is a playbook, the Output Reel offers to combine it with its source breakdowns into one document, the playbook first.
