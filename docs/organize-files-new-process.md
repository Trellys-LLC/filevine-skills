# Organize files: how it should work

Draft for Matt to confirm. The skill is `filevine-organize-files`. In one sentence: a person asks Claude to tidy one case, Claude shows a table of renames, moves and tag changes, and only after a yes does it make them, keeping a list that puts them back.

## Steps

1. **A person asks Claude to tidy a case** ("clean up the files on the Garcia case"). Starts it: any firm member with Filevine access.
2. **Claude reads the case** (files, folders, tags) and the firm's saved rules. If the firm has no rules yet, Claude helps write them first. Refusal: Claude cannot read the case (no access) and says so.
3. **Claude shows one table**: rows grouped as renames, moves and tag changes, each group with its count; every file shows its final name, folder and full tag list, and the rule that applied. Files with no rule are listed as "no rule" with the reason. Protected, produced or Bates-numbered files are marked in the table.
4. **The person says yes, strikes lines, or says no.** Nothing changes before a yes. A protected or produced file needs a separate yes from an approver (the firm's named attorney or office manager).
5. **Claude makes the approved changes,** up to the firm's batch size of files per table (25 unless the firm changes it; rows struck or marked no rule do not count), one at a time, checking each one. A change that fails is reported, not retried blindly.
6. **Claude saves the table as the undo list when it is approved, and updates it as it goes** (old name, old folder, old tags, per file) the person can find again, then tells the person what changed and what was skipped.
7. **To undo,** the person asks; Claude puts back the old name, folder and full tag list from the undo list.

## Detailed scenarios

- **S1, plain rename.** A paralegal asks Claude to tidy the Garcia case. Three files named "scan0012.pdf" sit in the firm's Medical folder, and the firm's rule says files there are named "Medical record - <date>". The table shows 3 renames, the paralegal says yes, Claude renames them and keeps the undo list. (Steps 1-6)
- **S2, hidden move.** A table has 20 renames and 1 move to "Correspondence". The move shows in its own group with a count of 1, so it is seen before the yes. (Step 3)
- **S3, tags replace.** A file has tags #intake and #urgent; the rule adds #medical. The table shows the final list "#intake #urgent #medical", so the file keeps all three tags, not just #medical. (Steps 3, 5)
- **S4, protected file.** A file sits in a protected folder. The table marks it "needs an approver's yes" and leaves it unchanged unless a named approver says yes in the chat (a firm that has named none cannot include protected files); then the table shows "included by <name>". (Steps 3, 4)
- **S5, no rule.** A file matches no rule. It is listed as "no rule" with the reason, and Claude does not guess. (Step 3)
- **S6, strike a line.** The paralegal strikes one row and approves the rest. Only the rest changes. (Step 4)
- **S7, name collision.** The new name is already in the folder, or two rows in one table would take the same name. The table shows the clash and asks; Claude adds no suffix. If Filevine still changes a name, Claude reports the name it actually used, and the undo list holds the old name. (Steps 5, 6)
- **S8, undo.** The next day the paralegal says the move was wrong. Claude reads the undo list and puts the file back with its old name, folder and all of its old tags. (Step 7)
- **S9, nowhere to keep the list.** The person cannot save the undo list anywhere. Claude gives it as text and says it will be lost with the chat unless they save it. (Step 6)
- **S10, Trellys firm (question, see list below).** The firm also has the Trellys product, which already reads and names files. What the skill does then is Matt's to say. (Step 2)
- **S11, cannot read the case.** The person asks for a case they have no access to. Claude says it cannot read it and changes nothing. (Step 2, refusal)
- **S12, a change fails.** One of five renames is refused by Filevine. Claude reports which file and why, does not try again blindly, and the undo list marks four done and one failed, and only the four are put back. (Step 5, refusal)
- **S13, no to the table.** The person says no to the whole table. Nothing changes, and Claude says so. (Step 4, refusal)
- **S14, undo after a later change.** Someone renamed a file again after Claude did. On undo Claude shows the file's current name against the saved one and asks before putting the old name back. (Step 7, refusal)

Every step and every refusal now has a scenario.

## Lines not yet traced to Matt's words (questions for him, one at a time; each is the lead's suggestion)

- A protected or produced file needs a separate yes from the firm's attorney or office manager.
- Files on hold, Bates-numbered or on an exhibit list are left alone.
- A file matching no rule is listed and not guessed.
- With no saved rules, Claude helps write them first.
- Any firm member with Filevine access can approve a table.
- How many files go in one go (belongs to the Design step).
- What the skill does for a firm that also has the Trellys product (S10). Matt asked for the same abilities both ways; he has not said whether the skill should hand over, work alongside, or just do the work.
- On undo, if someone has renamed the file since, Claude asks before putting the old name back (S14).
- If the person cannot save the undo list anywhere, Claude gives it as text with a warning (S9).
- The person may strike single lines from the table (S6); Matt said approval, not line by line.
