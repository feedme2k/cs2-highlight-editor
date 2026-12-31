---
name: cs2-highlight-editor
description: Plan, capture, edit and verify Counter-Strike 2 (CS2) highlights, fragmovies and funny moments from FACEIT demos, Steam Replay and voice chat. Для отбора фейлов и реакций, монтажа под музыку или диалог, синхронизации POV, игрового звука и субтитров, проверки и выпуска.
---

# CS2 Highlight Editor

Работай на запрошенном этапе. По одним демкам можно отобрать моменты и спланировать съёмку. Для монтажа проверь снятые дубли, звук, графику и выбранный мастер. Сохрани исходники и утверждённые решения. Анализ или экспорт сам по себе не даёт разрешения запускать CS2, менять настройки, отправлять или публиковать материалы.

## Выбери тип монтажа

- **Юмористическая нарезка.** Начни с [FACEITCOM](references/faceitcom.md). Ищи и от события к голосу, и от реплики к действию. Покажи ожидание, исход и ответ. Ритм задают речь и паузы. Когда в живом Steam Replay всё понятно, сохрани непрерывный кадр и его звук. До сокращения прослушай весь обмен, включая перебивки и смех.
- **Командный фрагмуви.** Пройди демки всей команды. Разметь трек, расставь ключевые серии и оставь место для входа в первый бой. В тизере дай узнать будущие сцены. Для самостоятельного музыкального интро выбери один зрительный мотив из всей библиотеки карт, оружия и движений. [THE MOON](references/the-moon.md) разбирает такое интро, две флешки и монтаж под цельную песню. [ECLIPSE](references/eclipse.md) показывает передачу POV и игру в дыму, [COLORS](references/colors.md) — камеру и две музыкальные главы.
- **Точечная правка.** Зафиксируй принятый мастер и границы изменения. Проверь [неизменность остального фильма](references/delivery.md#точечная-правка). Тайминги, графика и язык каждого примера относятся к конкретному выпуску.

## Отбор и синхронизация

[Демки, Steam Replay, матчи без записи и отбор](references/sources.md)

- Для командной подборки проверь [все раунды и POV своих](references/sources.md#отбор), включая игру после смерти автора записи. Steam Replay даёт голоса и исходный взгляд. Отсутствие момента в записи не исключает его из отбора по демке.
- В карточке укажи раунд, героя, тики или таймкоды, завязку, развязку и реакцию. Проверь состав и исход по демо или HUD. Выбирай моменты, в которых зритель быстро понимает ставки, решение и результат. Сохрани контекст ротации, гранаты или клатча.
- Разведи тики демо, PTS записи, кадры дубля и фильма. Сопоставь несколько общих событий в разных частях записи, проверь дрейф и разрывы. Повтори после смены камеры или скорости. Сохрани раздельные дорожки, где они есть. В смешанном звуке избегай удвоения выстрелов и фона.

## Оформление командного фрагмуви

Для этой серии используй [ECLIPSE · Umbra](references/eclipse.md) как образец карточек, ситуаций 2 v 4, HP и реплик. Сохрани композицию, шрифты и анимацию, под трек меняй цвет, блик и небольшую деталь. Интерфейс английский, речь на языке оригинала. Представь каждого героя один раз. До рендера [сверь портреты со списком героев](references/delivery.md#карточки-игроков), затем посмотри каждую раскрытую карточку в кадре.

Держи ленту до развязки серии даже через склейку, разделение экрана и смену POV. Добавляй строки по факту события без дублей. С новым раундом очисти ленту и дай увидеть смену обстановки. Число живых и HP сверяй по тикам текущего раунда и POV.

## Съёмка

Проверь [статус Steam и уведомления](references/capture.md#статус-steam-и-уведомления) до запуска игры для съёмки. Меняй статус только по поручению пользователя.

[Фоновые дубли CS Demo Manager, частота для замедления, библиотека и маршруты](references/capture.md)

Снимай решающее действие в POV игрока с запасом по обе стороны. Для [сцены со смоком](references/edit.md#когда-дым-решает-раунд) реши, что зритель должен знать до выстрела. Для [двух героев одного раунда](references/edit.md#одновременные-действия-своих) сними обе перспективы на общем интервале тиков. До длинной записи проверь [движение, тени и конец раунда](references/capture.md#частота-и-качество).

## Cinematic cameras

- For a shot that turns with a player, prefer Attach in cs.chrono Cinematic when available. Start just above and behind the right shoulder, or use the right hand for a close weapon angle. Choose which of pitch, yaw, and roll the camera inherits, and recheck the path after switching attachment points. Capture the take before closing the editor. Scene presets save settings, and camera keys are session-only. [cs.chrono Cinematic guide](https://cschrono.com/docs/cinematic)
- With HLAE, keyframe a reusable flythrough in `mirv_campath` and save it as XML. Keep the source keyframes with the map version and the demo tick or event that anchors the start. When reusing the route, load it in the target setup, align the start, and preview the full path against the map geometry. [HLAE CS2 command](https://doc.hlae.site/commands/AfxHookSource2/mirv_campath) · [Path saving, loading, and timing](https://doc.hlae.site/commands/AfxHookSource/mirv_campath)
- For a broadcast with LHM, use Scout Cinematic for round intros and Action Cinematics for event-based flythroughs such as a site execute or a key smoke. [LHM Scout Cinematic](https://lhm.gg/features/scout-ai)
- With stock CS2, stage a route in an offline demo using the spectator free camera. Save camera positions, angles, and FOV with the corresponding demo ticks. For an orbit around frozen action, hold the demo tick and advance the camera independently, capturing one frame per camera step if needed.
- Frame the shooter and the line of fire so the intended target and outcome stay readable. Check doorways and fast turns in the actual take. Use whole captured frames on flythroughs where blending or optical flow doubles moving players. If the edit needs an isolated kill feed, use native notifications from the captured footage and sync them to the confirmed kill ticks.

## Монтаж и звук

[Тизер, музыкальные акценты, серии, клатчи, HUD и реакции](references/edit.md)

- В музыкальном монтаже [собери вход в первый бой](references/edit.md#порядок-и-музыка) вместе с началом трека. Подведи взгляд к действию через ориентир, деталь и движение камеры. Проверь темп до второго боя включительно.
- В комедии сначала собери сцену с родными голосами. Если зритель пропускает важную деталь, попробуй [один звуковой акцент](references/comedy-sound.md) на первом читаемом кадре. Сравни с версией без эффекта. Дай услышать вдох, перебивку и смех, даже если для этого нужно продлить общий план.
- Различай смену POV, повтор и новый раунд. Снимай метку POV в кадре смены наблюдаемого игрока. Сохрани ожидание или TAB, если на них держится шутка. Проверь оружие, ленту, прицел и счёт до и после попадания.
- Игровой звук следует видимой камере. Для другого ракурса из Steam бери только речь и смех. На разделённом экране выбери один источник игры. [Как проверить микс и подписи](references/edit.md#голоса-и-микс).
- Для цельного трека зафиксируй музыкальную дорожку. Если сцены не помещаются, сократи ожидание, убери второстепенный повтор или целый раунд. [Сверяй попадания с атаками в исходнике](references/edit.md#порядок-и-музыка). В миксе с постоянным уровнем музыки выравнивай игру и речь отдельно.
- В командном фрагмуви при важном решении оставь короткий колл, покажи действие и его результат. Для [флешки под напарника](references/edit.md#флешка-под-напарника) свяжи бросок с конкретным выходом по тикам. Оставь реакцию на связанном плане в естественном темпе.
- Используй музыку и голоса с учётом разрешений для выбранной аудитории. Проверь цитаты на слух и подписывай только подтверждённых говорящих. Синхронизируй титры с фразами, не перекрывай прицел, ленту и важную часть HUD.

## Приёмка

[Покадровая проверка, A/B и частичная замена](references/delivery.md) · [Проверка SRT по сценам](references/delivery.md#проверка-субтитров) · [Выбор мастера, обложка, описание и субтитры для YouTube](references/delivery.md#youtube)

При сокращении разговоров [проверь пропуски в исходной записи](references/faceitcom.md#проверка-вырезанных-реплик). Сравни исходник, выделенные голоса и готовую сцену. В финальном SRT уже может не быть вырезанной реплики.

Посмотри экспорт со звуком в 1× до конца. Покадрово проверь решающие действия, непрерывность камер, случайный интерфейс и синхрон. Оцени титры на самом маленьком целевом экране. Выпускай версии от одного согласованного мастера. Проверь формат, fps, длительность, аудио и фактический размер с учётом лимита. Назови файлы, выполненные проверки, пробелы исходников и оставшиеся сомнения.
