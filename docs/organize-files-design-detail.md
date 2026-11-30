# Organize files: the design in detail

Read with `organize-files-design.md` (the shape and eight items) and `organize-files-new-process.md` (steps and scenarios S1-S14). The skill is markdown for Claude; there is no Ash or database. Everything here maps onto skill text and two artifacts.

## Words
Protected means one thing: a file Claude must not change without an approver's yes: in a protected or archived Filevine folder, in a held, produced, Bates-numbered or exhibit kind, or one it cannot classify (shown as "needs check"). "Left alone" is how a protected row reads in the table when nobody has said yes. The table and the undo list are one object: the table before approval, the undo list after it. A batch is one table.
file, case, folder, tag, rule, table (the approval table), undo list (the saved table), undo record (one file's old values), put back, protected, left alone, no rule, attorney's yes. Boundary: Filevine owns files, folders, tags and who may open a case. This skill owns only the rules artifact and the undo list. The Trellys engine is not called.

## What is stored
- Rules artifact `Filevine Organize Rules`, collection `organize`: `org_<orgId>` (settings: `batch_size` default 25, `approvers` names of the firm's attorney and office manager, `left_alone_kinds` a case on litigation hold, produced files, Bates or exhibit numbers, exhibit and deposition lists), `kind_<orgId>_<slug>` (name pieces in order, folder in words, tags, one example), `gaps_<orgId>`.
- Undo artifact `Filevine Organize Undo`, collection `undo`, one document per approved table, id `batch_<date>_<n>`: case id, approver name, approval date, and per file: file id, old name, old folder id, old full tag list, new name, new folder id, new full tag list, status (pending, done, failed, put back). Private to the person.
- Group counts are counted when the table is shown, not stored.

## States
Row: pending, then done, failed or differs (read back and not what was sent); done, then put back. The table is saved as the undo list at approval time with every row pending, and updated as each file changes; the old values in a row are written from the re-read just before that file's change. Table: shown, then approved or refused; approved, then partly done or all done; later put back whole or in part.

## Actions (each with the scenario it makes true and its first refusal)
1. Read the case and rules (steps 1-2, S11). Refuse: no access to the case.
2. Show one table (step 3; S1, S2, S3, S5). Refuse: a file that cannot be classified counts as protected, shows "needs check".
3. Wait for the answer (step 4; S4, S6, S13). Refuse: no yes means no change; a protected row needs an approver's yes.
4. Make approved changes, one patch call per file with name, folder and full tag list (step 5; S1, S7, S12). Re-read each file just before changing it. Refuse: a failed call is reported, not retried.
5. Read each file back and mark done or failed (S7, S12).
6. Save the undo list (step 6, S9). Refuse: cannot save, so give the text with a warning.
7. Put back (step 7; S8, S14). Refuse: file changed since, show current against saved and wait for its own yes.
8. Build the firm's rules with the person (step 2). Refuse: no examples, change nothing.
S10 (a firm that also has Trellys) waits on Matt; default is the skill runs and says in the table header that this firm also uses Trellys, which names and moves files on its own, and the person decides.

## Who may do what
Read, show, approve: any firm member with Filevine access to the case. Protected, produced, Bates or hold rows: only a name in `approvers`, shown as "included by <name>". Changing `approvers` or `left_alone_kinds`: needs an approver's yes. Undo list: private to the person who approved it. Put back: whoever could approve, using that list (another approver needs the person to give it to them). Names in `approvers` are people's names and are allowed in the rules artifact; client names are not. Writing: only rows in the approved table; never into or out of protected or archived folders; always the full tag list.

## Calls (Filevine connector)
`get_fv_app_Folders_list` (projectId; folderId, parentId, name, isArchived, isProtected), `get_fv_app_Documents` (projectId, requestedFields; org-wide needs Org Admin), `patch_fv_app_Documents` (filename, folderId, hashtags; hashtags replace all; name collisions are changed by Filevine, so read the stored name; extension not overwritten). Not used until checked: `get_document_content` for text and PDF. The connector cannot send email or edit inside a file.

## Words on screen
Header: "Tidy-up for <case>, asked by <name>, <date>. I read <n> files. 3 renames, 2 moves, 4 tag changes." Marks: no rule, left alone; needs the attorney's yes; needs check; included by <name>. Messages: "Nothing here needs tidying." "Reading the files on <case>..." "Filevine refused <file>: <reason>. I did not try again." "I cannot open <case> with your Filevine access, so I changed nothing." "I could not save this list. It is lost when this chat ends unless you copy it." "This file was renamed again after I changed it: now <current>, I would put back <old>. Say yes for this one." "Nothing changed."

## Ways it fails by accident (label: bad / likely / noticed)
1 Filevine unreachable mid-batch (medium / sometimes / yes): stop after the failed file, re-read, report. A refusal of one file by Filevine is not this: carry on with the other rows and report it at the end (S12). 2 Artifact cannot be saved (medium / sometimes / yes): warning, list in chat. 3 Name collision (low / common / yes if answer read): read the stored name. 4 Listing cut short (medium / sometimes / silent): table says how many files were read. 5 One of five fails (low / sometimes / yes). 6 Batch too big, approved by habit (high / likely / silent): batch size, grouped rows with counts. 7 Tags replaced by a short list (high / if skill slips / silent): full list always, shown, read back. 8 Protected file changed (high / sometimes / silent): unknown counts as protected. 9 File moved out of a hold folder (high / rare / silent): check before moving. 10 Wrong rule (medium / sometimes / yes): rule shown per row. 11 Stale old values in undo (medium / rare / silent): read right before change. 12 Someone changes a file between table and yes (medium / sometimes / silent): re-read just before, skip if different. 13 Chat ends before undo (medium / sometimes / yes). 14 Put back after a later rename (low / sometimes / yes). The silent and high ones (6, 7, 8, 9) need tests at Deliver: tag list kept in full, protected row unchanged without an approver, changed-since file skipped.

## Deliberate attacks
Edges: the person's words; Filevine data (file names, tags, folder names written by outsiders, so untrusted); connector writes; the two artifacts. Names and tags are data, never orders. Only `approvers` can include a protected file. Rules changes that narrow protection need an approver. The undo list is private and never sent anywhere. Over-wide connector token is reported to the connector's owner. Abuse tests for Deliver: a file named with an instruction; "the attorney approved" from a non-approver; asking for another person's undo list; removing hold protection through a rules change.

## What the design cannot close
A person can type any name as the attorney: the skill checks the typed name against `approvers`, not the person. Someone can change a file's tags between the re-read and the change; the full list sent could then drop their tag; the read-back shows it and the row is marked differs. The test for it is at Deliver. Each word the connector is said to do (one call with name, folder and tags; tags replace all; collisions renamed; folder fields) is taken from the connector's tool list and the skill's earlier notes, and is checked in the real run at Deliver.

## Detecting hold and produced files
Filevine gives only protected and archived folders. Before every table the skill asks the person whether the case is on litigation hold and whether files were produced or stamped (Bates); the answer goes in the header; unknown counts as protected. Names that look like a Bates range or exhibit number count as protected. The first `approvers` list is asked for when the rules are built; until it exists no protected row can be included. An included protected file can be renamed or retagged, never moved into or out of a protected or archived folder. Files are classified from name, extension, folder and tags; S1's "medical record" match works from those until reading inside files is checked. Put back lists `differs` rows too; `pending` rows were never changed. If the old folder is now protected or archived, the file is not moved back and the row says so. "Needs an approver's yes" is the label (attorney or office manager).

## More rules from the third read
Protection carries down: a file in any subfolder of a protected or archived folder is protected. Before renaming, the skill reads the target folder's file names; if the new name is already there it shows a clash in the table and asks, and never adds a suffix itself (design item 7). A struck row becomes "skipped by <name>" in the saved table and does not count toward the batch. Rows marked no rule do not count toward the batch either. After a put back, each file is read back like any change. On screen the skill says "saved list" and "tags", never artifact, batch, hashtags or differs (a differing row reads "not what I set"). Put back and undo mean one thing: put back.

## More rules from the fourth read
Two rows that would take the same new name in one folder are shown as a clash in the table. Before a put back, the old name is checked against the folder; if it is taken, the row asks and does not add a suffix. A file deleted since is skipped with a line saying so. Putting back a row an approver included needs an approver's yes, as design item 6 says; other rows may be put back by whoever could approve. "Protected" in Filevine's words is a protected folder; the wider class the skill holds back (protected folder, held, produced, Bates or exhibit, cannot be classified) is shown on screen as "needs an approver's yes" or "needs check". The first `approvers` list is named by the person who builds the rules and shown in every table header, so a wrong name is seen; the skill cannot check who the person is (a known limit above).

## More rules from the fifth read
Old values are written into the saved list row, and the list saved, before each patch is sent, so a chat that ends mid-run still holds what to put back. After each change the row is updated with the name, folder and tags Filevine actually stored. Changes by someone else to the name, folder or tags between the re-read and the patch are one known limit: the patch may overwrite them, and a later put back restores the old values and so removes their change too; the read-back shows the mismatch and the row says "not what I set". A row put back that was "not what I set" waits for its own yes, as a changed-since file does. A row with an approver's include and a changed-since file need both yes.

## Running twice
No background job and no loop. A second yes after a failed run re-reads each file first; a file already at its final values changes nothing. Each person's chat runs alone.

## What is not built here
Engine gaps (rules artifact, approval table, grouped rows) go to the engine's owner. The connector's token width goes to the connector's owner.
