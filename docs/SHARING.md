# Sharing Review-Master

The launch checklist and copy bank for sharing Review-Master.

## Positioning

**One-liner:** One skill for reviewing films and videos: captions, downloads, video reports with screenshots, filmmaker breakdowns, and cited story analyses.

**Short (10 words):** Captions, downloads, video reports, and cited story analyses for agents.

**Best audience:**
- filmmakers, editors and producers reviewing footage or researching a story
- writers and students analyzing a film, book or series
- researchers and teams turning long videos into written notes
- Claude, Claude Code and Codex users looking for skills

## Repository checklist

- [x] README opening: one-line pitch, install link, the reels table.
- [x] A sample output in the repository ([examples/](../examples/)).
- [x] `npx skills add evillollive/review-master` install line (lists the skill on skills.sh as people install it).
- [x] Keep the latest `review-master.skill` attached to the newest GitHub release.
- [x] No `export-ignore` in `.gitattributes`: Anthropic's plugin directory stops validation on it. The `.skill` build strips dev files in `scripts/build-skill.sh` instead.
- [ ] GitHub About line matches the one-liner above, with the `agent-skill` topic.
- [ ] A 60 to 90 second demo video, from a video you own or a public-domain one.

## Where to list it

| Where | How |
| --- | --- |
| [Anthropic's plugin directory](https://claude.ai/directory/manage) | Submit the repository from the developer portal (paid plan). Reviewed, then listed in claude.ai, Cowork and Claude Code. Run `claude plugin validate .` first. |
| skills.sh | Automatic from `npx skills add` installs. |
| skillsmp.com, claudemarketplaces.com, claude-plugins.dev, claudepluginhub.com | Crawl public GitHub repositories with a SKILL.md and skill topics. |
| claudeskills.info, skillsdirectory.com, lobehub.com/skills, smithery.ai | Free submission forms. |
| [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | Issue form on the web page only, one resource at a time; 14+ days old with ongoing work, or 100 stars. |
| [awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills) | Pull request; closed automatically under 10 stars. |
| [awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) | Pull request; needs real community usage and a description of 10 words or fewer. |

Communities: r/ClaudeAI and r/ClaudeCode, Show HN, LinkedIn. Most film subreddits ban self-promotion, so read each one's rules first.

## Copy

### Short post

```text
Review-Master is a free skill for Claude and other AI agents. Like a View-Master, it holds one reel at a time, and each reel does one job: captions, a copy of a video or its audio, a written report with timestamped screenshots, a filmmaker's breakdown of how a video was made, or a full story analysis of a film, book, or series.

https://github.com/evillollive/Review-Master
```

### Show HN draft

```text
Show HN: Review-Master, an open source skill for analyzing videos and stories with AI agents

It's a skill (a folder of instructions and scripts) that Claude Code, Codex, or the Claude app loads on demand. It downloads a video with yt-dlp, pulls captions or runs Whisper, and builds a contact sheet with ffmpeg, so the model scans one image instead of every frame before it picks screenshots and writes a timestamped report. The Plot Reel needs no video tools: it writes a cited story analysis of a film, book, or series, and a second agent checks each claim against the sources. Output is Markdown by default, with Word and PDF on request. AGPL-3.0.

https://github.com/evillollive/Review-Master
```

## Trust and safety language

Use this wording when people ask about blocked videos or privacy:

```text
The skill processes video locally. Source video files and frames stay on your machine. Audio is sent to Groq/OpenAI only if captions are missing and you configure a Whisper key.

For blocked sites, the supported path is user-authorized access: if you can watch the video in your own browser, yt-dlp can optionally use your browser cookies with your explicit consent. The skill does not spoof watch sessions, forge tokens, or automate hidden playback to bypass bot detection.
```
