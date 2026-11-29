# Organize files: how it works today

Draft for Matt to confirm. Facts marked (engine) were read from the Trellys engine on origin/main on Nov 29, not run. Facts marked (Hour) are from the Nov 13 Filevine Community Hour. Everything else is not yet known and is listed at the bottom as a question.

1. **A file lands in a case.** Staff upload it, an email attachment is filed, or a client sends it. It often keeps a poor name ("scan0012.pdf", "(1)" copies) and sits in the case's root or the wrong folder. Starts it: a person or an import. Comes out: a file with no useful name or place. Hurts: staff cannot find it later.
2. **Staff clean up by hand.** A paralegal opens the case, reads each file, renames it to the firm's standard, drags it to the right folder and adds tags. Nobody has a list of what changed. Hurts: slow, uneven between people, no undo except memory. (Hour: one firm already asks Claude to rename files to its standard.)
3. **A Trellys firm gets this done by the engine instead.** The engine reads the file (OCR, a model), names it from what it says and the firm's dictionary of names (engine: Files.Rename), moves it with a separate action (engine: Files.Move), and adds a "renamed" tag. A person can ask by tagging a file. Each change is written to an audit record. Hurts: only firms that have the Trellys product get it.
4. **Folders are cleaned up separately.** The folder agent fixes a case's folders (misspellings, copies, groups) and records each change so one change or the whole run can be undone (engine: FolderAgent).
5. **Protected things are left alone.** The engine refuses protected folders and never renames a file to get past a name already in a folder (engine: Files.Rename, Files.Move). By hand, staff must remember which files are produced, Bates-stamped or on hold. Hurts: this is the part people get wrong.
6. **Nothing tells a firm what it did.** No table of before and after is shown for approval outside the Trellys engine; undo depends on the engine's audit rows.

## What I do not know (questions for Matt, one at a time)

- Which of these steps does the Shamieh Law agent do today, and where does it live? (Matt: "we already built out some agent to do some of this for Shamieh. I don't know where that one lives.")
- Do firms without Trellys have any way to undo a bulk rename today?
- Who at a firm approves a bulk rename today: any staff member, or an attorney?
