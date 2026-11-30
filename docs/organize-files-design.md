# Organize files: the design (converged from three concepts, Nov 29)

Three concepts were made apart (minimal, bold, unexpected, one small model each, seeing only the new-process page and the design items). They agreed on most items. This is the one design.

## The shape

One markdown skill, `filevine-organize-files`, with a fixed sequence: read the case and the firm's saved rules; show one table; on a yes, change each approved line with one connector call (name, folder and the full tag list together); read each file back; keep the undo list; put back on request.

From the unexpected concept (adopted): the approval table is the undo list. Each row holds old and new name, folder and full tag list and a status (pending, done, failed, put back). The yes is recorded on that table. Undo is the same table read backwards.

Not adopted: the bold concept's parity check against the engine's planner (the connector gives the skill no way to call it) and its rule proposals after approval (extra scope; kept as an idea for later).

## The eight items, settled

1. **Batch size.** A table holds up to 25 files; a bigger case is several tables, each approved. Reason: a person must be able to read every row, which is also the defence against approving by habit. After each table, Claude reads the changed files back.
2. **Undo names.** The *undo list* is the saved table for one approval. An *undo record* is one file's old name, folder and full tags inside it. *Put back* is the action.
3. **Protect list.** Sources: Filevine's own protected and archived folders; the firm's saved rules (litigation hold, produced, Bates-numbered, exhibit lists). A file Claude cannot classify counts as protected, shows as "needs check" and the person is asked.
4. **No place to save the undo list.** It is always shown in the chat; it is saved as an artifact when the person can. If not saved, one warning at approval time that it is lost when the chat ends.
5. **"Seen".** The whole table text appears in the chat before the yes. The undo list header records the approver's name and the date.
6. **Undo scope and who.** One undo puts back the whole approved table; a single file is put back only when the person names it. Whoever could approve may undo. A protected line needs an approver's yes (the firm's named attorney or office manager). A file changed since is shown with its current name and waits for its own yes.
7. **Parity with Trellys.** The skill's rename, move and tag rules follow the engine's: plan before write, protected folders respected, no rename to dodge a name already in a folder. What the engine lacks (saved rules artifact, approval table, grouped rows) is reported to the engine's owner, not built here. Open: check what the connector's content call returns for text and PDF files before the skill names from content.
8. **Folders.** A second skill, `filevine-standardize-folders`, built after filing emails. This skill tells the person to standardize folders first.

## Matt's calls (Nov 29)

- S10: a firm that also has Trellys: the skill runs and says so in the table header. Matt: obvious, yes.
- Striking single lines from the table: allowed. Matt: "Why would we not do that?"

## Matt's idea (Nov 29, in his words)

"A table is fine, an artifact is better. That way they can skim it ... see the full list. And they can click a box or X or something or make a comment if they don't want it moved and tell you why. And then just like everything else, it should build an artifact just like the models do to understand how things should be named over time. So you kind of get your own map, like as a separate artifact."

Two parts: (1) the approval table is an interactive page, one line per file, a box to skip a line and a comment for why; the person submits and Claude changes only the ticked lines. (2) A separate saved page, the firm's naming map, like `Filevine Models`, that grows over time and is read next time. Part 2 is the rules artifact already in the skill. Part 1 is new and not yet in SKILL.md.
