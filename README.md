<div align="center">

# CS2 Highlight Editor

**Turn Counter-Strike 2 demos and recordings into a highlight reel with Codex.**

[Install](#install) · [Get started](#get-started) · [Example prompts](#example-prompts) · [Sample edit plan](#sample-edit-plan)

[![Watch on YouTube. A sample timeline moves from a wide shot to player POV and replay, with game audio and team comms underneath.](docs/timeline.svg)](https://youtu.be/HYYg4lt1_AI)

**[Watch the full edit on YouTube](https://youtu.be/HYYg4lt1_AI)** &nbsp; · &nbsp; 3:33 &nbsp; · &nbsp; 1080p60 &nbsp; · &nbsp; Russian team comms

</div>

> **[Jump to the final duel at 3:19](https://youtu.be/HYYg4lt1_AI?t=199)**
> Watch the last shot land in player POV. The edit then cuts to the opponent’s view with X-ray, giving the team reaction time to finish at normal speed.

## What it helps with

| Stage | What Codex can help you do |
| --- | --- |
| Select | Shortlist plays by round and demo tick or timestamp. Look for a clear setup, decisive action, and payoff. |
| Capture | Plan first-person and spectator angles. Add an opposing POV or demo X-ray when it explains something the first angle misses. |
| Edit | Keep the decisive action intact, choose readable round transitions, and give reactions room over relevant footage. |
| Mix | Sync separate recordings to shared game events, check for drift, and keep game audio and captions clear when music or team comms enter. |
| Deliver | Review the rendered cut, derive versions for different destinations, and check duration, frame rate, audio, and file size. |

**What you need**

The skill provides editing instructions for Codex. For new camera angles, use CS2 demo playback and a capture tool. For a finished video, give Codex access to recorded footage and an editor or media tools such as FFmpeg. If you only have a demo, start with a shot list.

## Install

### Use the Codex skill installer

Paste this prompt into Codex.

```text
Use $skill-installer to install cs2-highlight-editor from the root of
https://github.com/feedme2k/cs2-highlight-editor on the main branch.
Use the path "." and the destination name "cs2-highlight-editor".
```

Start a new Codex session if the skill does not appear after installation.

### Install for one project with Git

Run this command from the root of your editing project.

```sh
git clone https://github.com/feedme2k/cs2-highlight-editor.git .agents/skills/cs2-highlight-editor
```

Open that project in Codex. The skill instructions live in [SKILL.md](SKILL.md).

## Get started

1. Give Codex access to your CS2 demo (`.dem`), existing gameplay clips, or both. A demo can support a shot list. Footage is needed to assemble a cut.
2. Include any separate game audio, approved voice tracks, or music you can use for the intended audience.
3. Start your request with `$cs2-highlight-editor`. Specify what you want back, such as a shortlist, a capture plan, a rough cut, or a review. Include target duration, format, and any size limit that matters.

## Example prompts

**Shortlist a session**

```text
$cs2-highlight-editor Review the supplied demo and shortlist six moments
for a 60-second montage. For each, give the round, player, demo tick,
what sets up the play, and a suggested in point and out point.
```

**Plan coverage for a clutch**

```text
$cs2-highlight-editor Build a shot list for a 1v2 retake. Use a wide
spectator angle if it clarifies where the defenders are. Keep the final
duel intact in player POV and suggest a second angle only if it explains
the outcome. Mark any shots that still need capturing.
```

**Sync and review an edit**

```text
$cs2-highlight-editor Check sync between my gameplay clips and team
comms. Match two shared game events, flag any drift, and suggest where
captions would help. Review the rough cut for abrupt endings, duplicate
gunfire, and UI frames that should be trimmed.
```

**Prepare delivery versions**

```text
$cs2-highlight-editor Export the approved edit as a 1080p master and
a shareable MP4 under 80 MB. Preserve the source frame rate and verify
duration, audio playback, and actual file size in both exports.
```

## Sample edit plan

In this fictional 1v2 retake, a flash forces the first defender off their angle. The second defender swings as the player reaches the site.

| Edit time | Picture | Sound |
| --- | --- | --- |
| 0:00–0:02 | Wide spectator view establishes the two defenders. | Quiet music and game ambience. |
| 0:02–0:09 | Player POV follows the flash, entry, and both duels. Hold long enough to see the final elimination register. | Game audio leads. Dip music under the key action. |
| 0:09–0:13 | Labeled replay shows why the second defender swung. | Play the team reaction over the replay and caption the clearest line. |
