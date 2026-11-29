# Organize files: how it should work

Draft for Matt to confirm. The skill is `filevine-organize-files`. It renames files, moves them to the right folders and fixes tags, one case at a time.

## Steps

1. **A person asks Claude to tidy a case** ("clean up the files on the Garcia case"). Starts it: any firm member with Filevine access.
2. **Claude reads the case** (files, folders, tags) and the firm's saved rules. If the firm has no rules yet, Claude helps write them first. Refusal: Claude cannot read the case (no access) and says so.
3. **Claude shows one table**: rows grouped as renames, moves and tag changes, each group with its count; every file shows its final name, folder and full tag list, and the rule that applied. Files with no rule are listed as "no rule" with the reason. Protected, produced or Bates-numbered files are marked in the table.
4. **The person says yes, strikes lines, or says no.** Nothing changes before a yes. A protected or produced file needs a separate yes from the firm's own attorney or office manager.
5. **Claude does up to 25 files at a time,** each as one change (name, folder and the full tag list together), and reads each answer. A change that fails is reported, not retried blindly.
6. **Claude saves the undo list** (old name, old folder, old tags, per file) as a private artifact, then tells the person what changed and what was skipped.
7. **To undo,** the person asks; Claude puts back the old name, folder and full tag list from the undo list.

## Detailed scenarios

- **S1, plain rename.** A paralegal asks Claude to tidy the Garcia case. Three files are named "scan0012.pdf" and match the firm's "medical record" rule. The table shows 3 renames, the paralegal says yes, Claude renames them and saves the undo list. (Steps 1-6)
- **S2, hidden move.** A table has 20 renames and 1 move to "Correspondence". The move shows in its own group with a count of 1, so it is seen before the yes. (Step 3)
- **S3, tags replace.** A file has tags #intake and #urgent; the rule adds #medical. The table shows the final list "#intake #urgent #medical", and Claude sends all three, not just #medical. (Steps 3, 5)
- **S4, protected file.** A file sits in a protected folder. The table marks it "needs the attorney's yes" and leaves it unchanged unless the firm's attorney says yes in the chat; then the table shows "included by <name>". (Steps 3, 4)
- **S5, no rule.** A file matches no rule. It is listed as "no rule" with the reason, and Claude does not guess. (Step 3)
- **S6, strike a line.** The paralegal strikes one row and approves the rest. Only the rest changes. (Step 4)
- **S7, name collision.** Filevine adjusts a name that already exists in the folder. Claude reports the name Filevine actually used, and the undo list holds the old name. (Steps 5, 6)
- **S8, undo.** The next day the paralegal says the move was wrong. Claude reads the undo list and puts the file back with its old name, folder and all of its old tags. (Step 7)
- **S9, no undo place.** The person cannot make an artifact. Claude gives the undo list as text and says it will be lost with the chat unless they save it. (Step 6)
- **S10, Trellys firm.** The firm has the Trellys product, which already reads and names files. Claude says so and asks whether to use that instead. (Step 2; see item 7 in the design items)

Every scenario sits on a step, and every step has a scenario (step 1 in S1, step 2 in S10, and so on).
