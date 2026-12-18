# Fact sheet, scrub and second read

Contents: [The sheet](#the-sheet) · [An invented example](#an-invented-example) · [Reading notes](#reading-notes) · [The scrub](#the-scrub) · [The second read](#the-second-read)

## The sheet
`fact-sheet.md` is a numbered list, the crash only, grouped so a builder can find things:
1. **Setting:** when (month and rough time is enough), where (road or intersection), road layout (lanes each way, medians, turn lanes, signals or markings), posted limit, weather, light, surface.
2. **Vehicles, as roles:** each vehicle's type, direction, lane, movement (straight, turning, stopped) and estimated speed, and who recorded each.
3. **Sequence:** what each party did, in order, and each point of impact, as the papers record it.
4. **What the report concludes:** contributing factors, citations, tests given or not, in the report's own words.
5. **Statements and testimony:** what each witness says happened, attributed.
6. **Disagreements:** each one, both versions, both sources.
7. **Not known:** everything a film might be tempted to show that no paper gives.

Every line ends with its source: document and page, and the box, line or photo number where it helps ("crash report p.3, speed box"; "scene photo 7"; "client's deposition pp.18-19"). Use the document's printed page numbers and say so at the top. A line with two sources cites both.

## An invented example
(Invented. Not from any case.)

> 4. **Speed limit:** posted 35 mph (crash report p.2, speed-limit box). **Disagreement:** the eastbound driver's written statement says 40 (statement p.1).
> 9. **The eastbound car:** a pickup, eastbound in the inside lane, going straight, estimated 30 mph by the officer (crash report p.2, vehicle 1 boxes).
> 14. **Impact:** the officer's diagram shows the pickup's front striking the sedan's passenger side, marked "not to scale" (crash report p.5, diagram). **Disagreement:** scene photos 3 and 4 show damage on the sedan's rear passenger door and rear wheel, behind where the diagram places it.
> **Not known:** where in the intersection the sedan was when struck; how far apart the cars were when the pickup's driver first saw the sedan; whether the signal was green or yellow for the pickup (the report marks "signal" and leaves the phase blank, p.2).

## Reading notes
`reading-notes.md` lists what was read (name, folder, pages) and what was left closed and why, how documents were reached, and anything odd: a scan whose text layer is garbled, a report bundled behind a cover letter, a diagram marked not to scale, a document that turned out to hold health information. Never copy health information into it; "held health information, closed" is enough.

## The scrub
The clean copy `fact-sheet-clean.md` is the only thing step 2 sees. Take out, and replace with roles or neutral words:
- Names of anyone: client, other drivers, passengers, witnesses, officers, doctors, owners.
- Numbers that point to the case or a person: case, docket, crash report, citation, claim and policy numbers; plates, VINs, licence numbers; birth dates, ages if they identify, addresses, phone numbers.
- Health: injuries, illness, a medical event behind the wheel, death, transport, paramedics, treatment, medication, alcohol or drug results. Where the report gives a health reason for driving, keep only its neutral label ("driver condition").
- Anything about the lawsuit beyond "the case is open": parties, court, insurers, limits, damages.

Keep the month, the road, the vehicle types and the sequence; those are the crash. A version meant to leave the firm may also need the city, the vehicle make and year and any "her" or "him" taken out; decide that at the use step.

Write `deny.txt` (one term a line: every name, every number above, the street address if one is given) beside the raw papers, then run `check_sheet.py scrub`. It also searches a built-in list of health words. Record each hit and what was done in `scrub-check.md`. A hit that is a line forbidding the thing ("show no injuries") is fine; note it.

## The second read
Give a fresh reader the raw sheet, the papers, and this form, without the first reader's notes or reasoning. One row per fact:

| # | Cited page | Reads as the sheet says? | If not, what the page says | Notes |
|---|---|---|---|---|
| 4 | crash report p.2 | confirmed | | |
| 9 | crash report p.2 | wrong | officer's estimate 25, not 30 | |
| 14 | photos 3-4 | confirmed | | rear wheel also bent |

Also ask the reader: is anything on the cited pages that the sheet left out and a film would need? Any disagreement the sheet missed? Fix the sheet from the answers, re-run the scrub, and keep `second-read.md` with the film's work files.
