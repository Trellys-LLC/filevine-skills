---
name: case-reenactment
description: Use when turning a personal-injury or vehicle-crash case's papers (police report, scene photos, statements, pleadings) into a reenactment or accident video, or when checking such a film before a firm relies on it or shows it to anyone.
license: Apache-2.0
---

# Case reenactment

A reenactment film shows how one crash happened, using only what the case's own papers say, and shows plainly where they are silent or disagree. It is honest before it is pretty: a gap stays a gap on screen, and anything drawn is labelled as drawn.

The work has two steps that never mix. **Step 1** reads the papers and writes a fact sheet, each line naming its document and page. **Step 2** builds the film from a scrubbed copy of that sheet only. Between them sit the scrub and a second reader's check.

## When to use
- A firm hands over a folder of crash papers and asks for "a video of how it happened", an accident animation, a reenactment, or a demonstrative.
- A reenactment already exists and someone wants to show it outside the firm (adjuster, mediator, opposing counsel, jury).
- Not for a firm's own product or marketing film.

## The flow
| # | Step | Makes | Who may see the papers |
|---|---|---|---|
| 0 | Gather | a case folder (any firm's papers; Filevine is one way to fetch them) | the reader only |
| 1 | Read | `fact-sheet.md`, `reading-notes.md` | a model or person with cover for client papers |
| 2 | Scrub | `fact-sheet-clean.md`, `scrub-check.md` | same |
| 3 | Second read | `second-read.md`: every fact confirmed, wrong, or not found | a fresh reader with cover |
| 4 | Outline | `outline.md`: scenes from the clean sheet, each line tagged with its fact number | anyone, clean sheet only |
| 5 | Build | the film, from the clean sheet (`references/film.md`) | clean sheet only |
| 6 | Trace | `trace.md`: every spoken line and drawn thing mapped to a fact, or listed as drawing | clean sheet only |
| 7 | Use | the use note: internal understanding, or a demonstrative after a lawyer's check | the lawyer |

Fact-sheet shape, scrub list and second-read form: `references/fact-sheet.md`. Building the film: `references/film.md`. Showing it to others: `references/use.md`. Run `scripts/check_sheet.py` on every sheet (see Checks).

## Step 0: the case folder
Input is a folder of the case's documents, so any firm can use this. Ask for the crash papers: the police or crash report (every page, including the diagram and narrative), any investigation or reconstruction report, scene and vehicle photos, recorded and written statements, depositions on how it happened, and the complaint and answer.
- Given the firm uses Filevine, when fetching, then use the Filevine connector (and `trellys-files` if downloading to a folder) read-only and copy only the crash papers into a local working folder. Write, rename, move or tag nothing in Filevine. If reading needs a write, stop and say so.
- Given the folder also holds medical records, bills or a discharge summary, when reading, then leave them closed. A crash is built from crash papers; the film needs no health information.

## Step 1: read, and write the fact sheet
Read every crash paper before writing. Start with the police report, then investigation, photos, statements, pleadings; open other non-medical papers only if a crash fact is still missing.
- Given a fact, when it goes on the sheet, then it names its document and page ("crash report p.3, speed box"), and quotes the document's own words where the wording matters.
- Given two papers disagree (the diagram says head-on, the photos show a driver's-side hit), when the sheet is written, then both versions are written, each with its source, marked **Disagreement**. The reader does not pick a winner.
- Given no paper says something (which way the car ahead moved, how far apart the cars were), when the sheet is written, then it goes under **Not known**. Nothing is filled in from common sense, the attorney's memory, or what usually happens.
- Given the attorney says "I know what happened: she was going 40", when the papers say otherwise or nothing, then the sheet keeps the papers' version and notes the attorney's account as a claim to find a source for. The film shows the papers.
- Roles replace names: "our client's car", "the northbound car", "the other driver", "the witness".

## Step 2: scrub before anyone without cover sees it
The fact sheet holds client papers. Only a model or service the firm's papers may go to (one covered by a BAA, private/local hosting, or the firm's approval) reads the papers or the raw sheet. Script models, voice services and anything else without that cover see only the clean copy.
- Given the raw sheet, when the clean copy is made, then it drops names, case, docket, report and citation numbers, plates, VINs, addresses, birth dates, policy numbers, and every health word (injury, illness, condition, treatment, death, paramedics, medication), while keeping the crash itself.
- Given the report gives a health reason for how someone drove, when it is scrubbed, then the clean copy keeps the report's neutral label ("driver condition") and nothing more.
- Given the clean copy is written, when the scrub is checked, then `scripts/check_sheet.py scrub` runs with the case's own names and numbers as a deny list, and every hit is fixed or explained in `scrub-check.md`.

## Step 3: a second reader checks every fact
Before anything is built, a fresh reader who has not seen the first reader's reasoning takes each line of the raw sheet and its cited page and marks it **confirmed**, **wrong** (with the right reading) or **not found**. Use a different model from the first reader, or a person at the firm, either with cover for the papers.
- Given a fact comes back wrong or not found, when the sheet is fixed, then it is corrected from the page or moved to Not known; it is never kept "because it's probably right".
- Given a fact rests on a scanned checkbox or a handwritten box, when it is checked, then the reader looks at the page image, not the text layer.
- Given a deadline, when the second read is planned, then it still covers every fact. Checking only the "load-bearing" ones is a partial read: the film stays inside the firm and says on screen "Facts not yet checked by a second reader" until the rest are done.

## Steps 4 to 6: outline, build, trace
Build from the clean sheet only; the builder never opens the papers. Every spoken line and every drawn thing traces to a fact number: in `outline.md`, each `Narration:` and `On screen:` line ends with its facts, `[F4, F9]`, or `[drawn]`. Drawn parts (paths, speeds, spacing, the road's shape) carry an on-screen label that they are illustration, not to scale. How: `references/film.md`.

For the film itself (`references/film.md`), let the picture set the clock, burn in captions, audition the final voice before recording in one take, verify the audio with a speech-to-text read-back (such as Whisper), keep any music bed quiet and neutral, and master to -14 LUFS. The final voice is auditioned for every film, even when someone asks for "the same voice as last time": that voice joins the audition as one candidate (`references/film.md`, Voice).

## Step 7: who it is for
A film for the firm's own understanding and a demonstrative shown to others are different things. Showing one outside the firm needs a lawyer's check first. `references/use.md`.

## Checks
Run `scripts/check_sheet.py` from this skill's directory (or pass its full path):
```bash
python3 scripts/check_sheet.py sources work/fact-sheet.md                          # every fact names a document and page
python3 scripts/check_sheet.py scrub work/fact-sheet-clean.md --deny work/deny.txt  # names, numbers, health words
python3 scripts/check_sheet.py trace work/outline.md work/fact-sheet-clean.md       # every outline line cites a fact that exists
```
Each prints its findings and exits 1 on any. `deny.txt` (one term a line: the parties' names, the report, docket and citation numbers, plates) stays with the raw papers and never goes to the builder.

## Common mistakes
- Letting the attorney's memory, the complaint's adjectives, or "what must have happened" into the sheet. The complaint is one side's account: cite it as that.
- Smoothing a disagreement into one version so the film is cleaner. Show both.
- Drawing a path, swerve direction or spacing that no paper gives, with no label.
- Sending the raw sheet, or a paper, to a script model or voice service to "save time".
- A dramatic score, crash sounds or a narrator who blames. The film shows; the lawyer argues.
- Skipping the second read because the first reader cited pages. Citing a page is not reading it right.
