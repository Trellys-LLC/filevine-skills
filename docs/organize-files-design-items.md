# Organize files: items to settle in Design

Matt, by voice, Nov 29: "These gaps are design details, not purpose, so you're working at the wrong level. Accept the purpose as it stands and settle them in design."

Purpose accepted as it stands. The Define readers' remaining findings are design details, to settle in the Design stage:

1. Batch size 25: is it a limit or a how? (written in two places)
2. "Undo" names three things: the saved record, putting the files back, and the artifact that holds the record. Name them separately.
3. Protect list (holds, produced files, exhibits) comes from the attorney voice, not from Matt's words. Decide how the skill learns each and what it does when it cannot tell (current default: ask the person, treat unknown as protected).
4. Undo list as text vs "saved outside the chat": resolve the fallback so no line contradicts another.
5. "Matt has seen it": the exact form (what he reads, where).
6. Undo scope: does one undo cover the whole approved table or one line, and who may approve an undo.

## Item 7: parity with the Trellys system (Matt, Nov 29)

Matt: "the skills that we create should be able to do the same things that we can do in our system and vice versa."

Meaning for Design: whatever the Trellys engine does to a firm's files (rename to the firm's standard name from what the file says, move to the right folder, tag, plan before writing, audit and undo), the skill must be able to do too, and what the skill can do, the engine must be able to do too.

To settle in Design:
- What the skill needs to read a file's content for naming (the connector's document-content call returns images as base64 text; check what it returns for text and PDFs), since the engine names from content.
- A side-by-side list of the engine's rename, move and tag rules and the skill's, with every difference marked "skill lacks" or "engine lacks".
- The "engine lacks" half (the rules artifact, the approval table, grouped rows by kind) belongs to the engine's owner; report it to them, do not build it here.
Engine facts read from origin/main: Files.Rename (name only, plan mode, protected-folder gate, one namer from analysis), Files.Move (own action, never renames to dodge a collision), FolderAgent (folders only, per-change undo).

## Item 8: folders are a second skill (Matt, Nov 29)

Matt: "One is standardize folders and the other one is like clean up files or something."

Default taken (undo by saying so): two skills. `filevine-organize-files` (rename, move files, tags; being built now) and a new `filevine-standardize-folders` (the engine's folder agent as a skill), built after filing emails, as its own Grimoire piece. The files skill tells the person to standardize the folders first.
