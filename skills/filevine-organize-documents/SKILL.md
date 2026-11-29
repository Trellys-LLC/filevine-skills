---
name: filevine-organize-documents
description: Use when a firm wants its Filevine documents cleaned up: wrong, thin or "(1)" names, files in the wrong folder, missing or wrong tags; or when setting, reading or improving the firm's naming, folder and tag rules.
license: Apache-2.0
---

# Organize documents

Draft, not released. Renames Filevine documents, moves them to the right folders and fixes their tags, all to the firm's own rules. Keeps those rules in an artifact so the team shares them and they improve with use.

The names, folders and tags are the firm's. Never invent a rule or reuse another firm's. If the firm has no rules yet, build them with the person from examples (below) before changing anything.

## The rules artifact

One artifact titled `Filevine Organize Rules`, same pattern as `Filevine Models` (see `filevine-firm-model`): find it by title (page the list), create it if missing, keep the oldest if two exist, write with `ArtifactData` `set` or `batch` and `if_version`. Template and document shapes: `references/rules-template.md`. Store rules and example patterns only: no client names, no document contents, no real folder names that carry a client's name.

## One call, three changes

All three go through `patch_fv_app_Documents`. Send only the fields you mean to change.

- **Name:** `filename`. A name that already exists is changed automatically, so read `filename` in the answer. An extension in the new name is not applied over the original one.
- **Folder:** `folderId`. Find folders with `get_fv_app_Folders_list` (flat list with `folderId`, `parentId`, `name`, `isProtected`). Never move a file into or out of a protected or archived folder; leave it and say so.
- **Tags:** `hashtags` **replaces all the tags**. So read the document's current tags first and send the full final list, never just the new tag. Sending a short list silently removes the rest.

## Habits

- Read first. List documents for one case with `get_fv_app_Documents` (`projectId`, `requestedFields`). Org-wide listing needs Org Admin; ask for a case.
- Propose before doing: for one case, show a table of file, change (name, folder, tags: before and after) and the rule that applied. Wait for a yes, or for the person to strike lines. Do a case at a time, in small batches, and re-read each answer.
- Where no rule fits a file, leave it and list it as "no rule", never guess.
- Say what changed and what was skipped. Keep an undo list for the person with, per file, the old name, old folder and old tags exactly as read. To undo, patch those back (all of the old tags, as a full list).
- Claude cannot change what is inside a document. It can read, rename, move, copy, tag and lock.
- If a call fails, do not retry it blindly: re-read the document first to see what state it is in.

## Building the rules

1. Ask the person for three or four files that are named, filed and tagged well, and three or four that are not.
2. Draft one rule per kind of document in the template: the name pieces in order, which folder it belongs in (by folder name or path in words), and which tags it carries, with one example each. Show them.
3. Save only what the person approves. Add a line to `gaps` for anything assumed.
4. Start with names only if the person prefers; folder and tag rules can be added later.

## Problem reports

When this skill has a problem, or the person has an idea to improve it, report the general issue only. Do not send any details, names or document contents. (The endpoint is not built yet; until it is, tell the person.)

Basics (connecting, org ID, response shapes): use the `filevine` skill.
