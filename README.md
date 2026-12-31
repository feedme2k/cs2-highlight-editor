<div align="center">

# CS2 Highlight Editor

**Turn CS2 demos, game recordings and team comms into a fragmovie or a comedy edit with Codex.**

[Install](#install) · [Get started](#get-started) · [Example prompts](#example-prompts) · [Sample edit plan](#sample-edit-plan)

[![Watch on YouTube. A sample timeline moves from a wide shot to player POV and replay, with game audio and team comms underneath.](docs/timeline.svg)](https://youtu.be/HYYg4lt1_AI)

**[Watch the full edit on YouTube](https://youtu.be/HYYg4lt1_AI)** &nbsp; · &nbsp; 3:33 &nbsp; · &nbsp; 1080p60 &nbsp; · &nbsp; Russian team comms

</div>

The linked 1080p example is an earlier film. See [FACEITCOM](references/faceitcom.md) for a comedy edit built around team calls, mistakes and reactions. The 1440p60 case studies cover [COLORS](references/colors.md), [ECLIPSE](references/eclipse.md) and [THE MOON](references/the-moon.md).

**[Watch THE MOON](https://youtu.be/_1Iyrf2wR_c)** · 1440p60 · English subtitles. Follow [two flashes into two duels at 0:38](https://youtu.be/_1Iyrf2wR_c?t=38) or [watch the final four kills at 2:21](https://youtu.be/_1Iyrf2wR_c?t=141). The song runs uninterrupted across 17 rounds from six matches.

**[Watch FACEITCOM #1](https://youtu.be/yUhhByCIPmE)** · English subtitles. Listen to [the question at 0:36 and the pause before the reply](https://youtu.be/yUhhByCIPmE?t=36). Hear [the request at 2:13](https://youtu.be/yUhhByCIPmE?t=133), then catch the pop on the kill feed at 2:18. Watch [five flashes from the other team’s POV at 4:20](https://youtu.be/yUhhByCIPmE?t=260) and [the 1 ms scoreboard joke at 4:50](https://youtu.be/yUhhByCIPmE?t=290).

## Практика монтажа CS2

Вызови `$cs2-highlight-editor` и укажи, на каком этапе нужна помощь. По демкам можно составить шот-лист с тиками. Для фильма нужны снятые планы или отдельное поручение на съёмку. Материалы конкретного проекта в навык не входят.

| Задача | С чего начать |
| --- | --- |
| «Сохрани трек целиком. Как связать интро с первым выстрелом и показать, кто дал две флешки?» | [THE MOON. Визуальный мотив, командная игра и попадания в музыку](references/the-moon.md) |
| «У каждого героя есть своя аватарка? Покажи карточки прямо из монтажа» | [Сверка состава, исходников и кадров](references/delivery.md#карточки-игроков) |
| «Собери смешные моменты. Как показать фейл с флешками, чтобы было понятно, над чем смеются?» | [FACEITCOM. От событий и войса до шутки в кадре](references/faceitcom.md) |
| «Когда дать короткий чпок, а когда оставить паузу, выстрел или смех?» | [Звук в комедии. 16 сцен с таймкодами и приёмы для CS2](references/comedy-sound.md) |
| «Фраза оборвалась в записи или мы её вырезали? Проверь, что пропало до ответа» | [Сверка склеек и исходной речи на Anubis](references/faceitcom.md#проверка-вырезанных-реплик) |
| «Среди этих демок две без Steam. Найди редкие моменты наших и отметь, где реально слышна реакция» | [Источники, сокращённый список и привязка звука](references/sources.md) |
| «Спланируй заход за плечо и замедление до 0,2× для 60p» | [Съёмка и камера](references/capture.md) · [Cinematic cameras](SKILL.md#cinematic-cameras) |
| «Собери тизер без развязок, удержи ленту при смене POV и дай услышать ответ команды» | [Монтаж, графика и звук](references/edit.md) |
| «Один игрок забирает двоих, второй завершает раунд. Когда передать ему кадр? А если они стреляют одновременно?» | [Два решения из ECLIPSE с таймкодами](references/eclipse.md) · [Синхронизация POV](references/edit.md#одновременные-действия-своих) |
| «Вернёмся к предыдущей версии. Подготовь обложки, описание и английские субтитры» | [Проверка мастера и выпуск на YouTube](references/delivery.md#youtube) |
| «Меняем только середину интро. Покажи A/B и проверь, что звук и остальной фильм не изменились» | [Проверка и версии](references/delivery.md) · [Пример COLORS](references/colors.md) |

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

**Build a comedy cut**

```text
$cs2-highlight-editor Найди смешные эпизоды во всех приложенных демках
и записях войса. Для каждого дай таймкод, завязку, видимый исход и ответ.
Отметь, где хватит Steam Replay, где нужен другой POV и какой звук оставить.
Отдельно перечисли сцены, которым не хватает контекста.
```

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

## Check dialogue cuts

The [voice cut checker](scripts/check_voice_cuts.py) lists skipped and revisited sections of the original recording. Add marked lines or laughter to catch missing replies and clipped endings. Use Python 3.9+ from the skill folder. [CSV examples and a 3.98-second gap in FACEITCOM](references/faceitcom.md#проверка-вырезанных-реплик)

```sh
python scripts/check_voice_cuts.py cuts.csv
python scripts/check_voice_cuts.py cuts.csv --marks marks.csv
```

## Check player cards

Use the [card checker](scripts/check_cards.py) with Python 3.9+ and Pillow. It compares an independent list of featured players with the actual card inputs. With FFmpeg it can also extract a frame for each introduction from the rendered film. [CSV fields and review steps](references/delivery.md#карточки-игроков)

```sh
python scripts/check_cards.py heroes.csv cards.csv
python scripts/check_cards.py heroes.csv cards.csv --video film.mp4 --frames-dir review-cards
```

## Check a subtitle track

Use the read-only [SRT checker](scripts/check_srt.py) with Python 3.9+ from the skill folder. It flags numbering, timing and overlap issues. Supply the final edit list to catch captions spilling into another scene.

```sh
python scripts/check_srt.py film.en.srt
python scripts/check_srt.py film.en.srt --scenes scenes.csv --fps 60
```

Use UTF-8 and a CSV header of `start_frame,end_frame_exclusive`. Count frames from zero. The end frame belongs to the next interval. Review intentional dialogue bridges by ear. [Timing examples and exit codes](references/delivery.md#проверка-субтитров)

## Sample edit plan

In this fictional 1v2 retake, a flash forces the first defender off their angle. The second defender swings as the player reaches the site.

| Edit time | Picture | Sound |
| --- | --- | --- |
| 0:00–0:02 | Wide spectator view establishes the two defenders. | Quiet music and game ambience. |
| 0:02–0:09 | Player POV follows the flash, entry, and both duels. Hold long enough to see the final elimination register. | Game audio leads. Dip music under the key action. |
| 0:09–0:13 | Labeled replay shows why the second defender swung. | Play the team reaction over the replay and caption the clearest line. |
