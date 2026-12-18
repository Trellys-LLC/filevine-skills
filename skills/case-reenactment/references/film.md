# Building the film

Contents: [Shape](#shape) · [Scenes](#scenes) · [Drawn parts](#drawn-parts) · [Words](#words) · [Voice](#voice) · [Sound](#sound) · [Trace](#trace) · [Craft standards](#craft-standards) · [Credit](#credit)

The builder works from `fact-sheet-clean.md` and nothing else. If a scene needs a fact the sheet lacks, it goes back to step 1 as a question; the builder does not guess or look.

## Shape
An explainer, 16:9, narrated, captions burned in. Usually 60 to 90 seconds; as long as the crash needs and no longer. Before anything moves, show the storyboard as still frames and get them approved; at each look decision (the road drawing, the car shapes, the labels) offer two or three real options rather than one. Record each pick in `direction-notes.md` with the date. Render every version to a new file name.

## Scenes
One idea per scene, in the order things happened. A typical crash film:
1. **The question.** One line on what the film shows, in the viewer's terms. For the firm: "How the crash in this case happened, from the case papers." Not a title card with the case name.
2. **The place.** The road from above: lanes, medians, markings or signals, the posted limit, the light and weather. Labels come in as each is said.
3. **The cars.** Each car enters on its line, in its lane and direction, labelled by role and the speed the papers give, with who gave it ("officer's estimate 30 mph").
4. **The sequence.** What each did, in order, at a pace you can follow. Slow the picture down for the moments that matter; never speed the voice.
5. **The impact.** Where the papers put it. If they disagree, show both, side by side or one after the other, each tagged with its source; the film does not choose.
6. **What followed.** Where the cars came to rest, what the report concludes, citations, tests given or not, in the report's words.
7. **What the papers don't say.** The gaps that matter, said plainly. Then a still close: the source list and the illustration label, held a few seconds. No recap, no slogan.

When a card or the narration names several things (four lanes, a turn lane, a median and the limit), light them one at a time as each is said, holding each about a second, then hold the whole for a beat. A card that lights all at once while the voice lists them reads as a jump.

## Drawn parts
Anything the papers do not measure is drawing: the shape and width of the road, the exact paths, the swerve, the spacing between cars, how fast each car moves across the screen relative to the others, where a sign stands, when in the film each impact happens.
- Given the film draws any of these, when it plays, then a label reads "Illustration: not to scale" for the whole drawn section, not only on the close, and the close lists what was drawn.
- Given the papers give a speed but the animation cannot move cars at true relative speeds, when it is shown, then the speed is printed beside the car and the label says motion is not to scale.
- Given the papers say a car "moved over" but not which way, when it is drawn, then it fades out of the lane or is shown with "direction not recorded", not drawn into a lane the papers never name.
- Given an officer's diagram is used as the basis, when it is redrawn, then the film says it is redrawn from the officer's diagram, and carries the diagram's own "not to scale" if it has one.
- Use real scene or vehicle photos only as small insets, only if the clean step allows, and never photos of people, plates or injuries.

No crash sound effects, no slow-motion replays of the hit, no red flashes. The film shows what the papers say; it does not argue.

## Words
Write the narration the way a person would tell a friend what happened. Read every line aloud and ask whether anyone talks like that. Phrases like "what needs doing" are not how people speak; "what has to happen next" is. Short sentences, one fact each, in the order things happened.
- Roles, the same ones every time: "the northbound car", "the pickup". For a film that may leave the firm, neutral roles rather than "our client".
- Attribute anything single-source or disputed out loud: "the officer estimated", "the driver says", "the photos show".
- Say numbers as people say them ("about two hundred feet", "three twenty-five in the afternoon"). No abbreviations, dots or dashes in the voice script ("C R V" or "the SUV", not "CR-V"). Scan for words with two pronunciations (lead, read, live, close, minute, record, object, present) and swap them.
- Captions may show what the voice says plainly ("I-10"); the voice script spells it for the ear ("I ten").
- No blame words the papers don't use ("reckless", "slammed"). Use the report's words or plain ones ("struck", "hit").

## Voice
Drafts can use a local text-to-speech voice (such as macOS `say` or a local model). The final voice is chosen by audition, never assumed: voice the same two hard lines (a number, a road name, the hardest word in the script) with three or four candidate voices, including any the owner liked before, and let the owner pick by ear. Then record the whole narration in one take with a fixed voice, emotion and speed, place each line at its picture time by adding silence only, and read the render back with a speech-to-text check (such as Whisper), word by word, checking every number, road name and role. The voice service sees only the clean script.
- Given the owner says "use the same voice as last time", when the final voice is chosen, then that voice goes into the audition as one candidate on this film's own hard lines, beside two or three others, and the owner picks by ear. A voice picked for one film is not this film's pick: a voice liked on one film has been called bad on the next, and a crash film's tone differs from a product film's. Skipping the audition saves a few minutes and risks the whole take.

## Sound
A crash film may run with no music. If it has a bed, it is quiet and neutral, never tense or sad, and mixed cleanly (about 20 dB under the voice, ducked under speech, gentle top end, the master at -14 LUFS, true peak -1.5 dBTP or lower).

## Trace
After each render, `trace.md` lists every spoken line and every drawn element with the fact number it rests on, and a separate list of everything that is drawing, not fact. Anything in neither list is cut. `check_sheet.py trace` confirms each `[F12]`-style tag in the outline points to a fact that exists in the clean sheet.

## Craft standards
- **The picture sets the clock:** hold dense diagrams and multi-part cards long enough to read comfortably alongside the narration, without speeding the voice.
- **Captions:** burn in clear, readable captions across the film and check them against the speech-to-text read-back.
- **Loudness:** target -14 LUFS integrated, true peak -1.5 dBTP or lower (checkable with `ffmpeg`, for example `ebur128` or `loudnorm`).
- **Contact sheet:** export a contact sheet of frames across every render and inspect it yourself for anything early, late, unlabelled, clipped or frozen.

## Credit
Stills before motion, options at each look decision, direction notes and numbered versions are adapted from SallyRS/video-director (MIT licence, copyright (c) 2026 Sally Slater). Its licence notice is in the skill's `CREDITS.md`.
