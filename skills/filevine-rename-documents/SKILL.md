---
name: filevine-rename-documents
description: Use when a firm wants its Filevine document names cleaned up or made consistent, when a file has a wrong, thin or "(1)" name, or when setting, reading or improving the firm's naming rules.
license: Apache-2.0
---

# Rename documents

Draft, not released. Renames Filevine documents to the firm's own naming rules, and keeps those rules in an artifact so the team shares them and they improve with use.

The firm's names are the firm's. Never invent a pattern or reuse another firm's. If the firm has no rules yet, build them with the person from examples (below) before renaming anything.

## The rules artifact

One artifact titled `Filevine Rename Rules`, same pattern as `Filevine Models` (see `filevine-firm-model`): find it by title (page the list), create it if missing, keep the oldest if two exist, write with `ArtifactData` `set` or `batch` and `if_version`. Template and document shapes: `references/rules-template.md`. Store rules and example patterns only: no client names, no document contents.

## Habits

- Read first. List documents for one case with `get_fv_app_Documents` (`projectId`, `requestedFields`). Org-wide listing needs Org Admin; ask for a case.
- Renaming is `patch_fv_app_Documents` with `filename`. Send only the fields you mean to change: `hashtags` replaces all tags, `folderId` moves the file. A name that already exists is changed automatically, so read `filename` in the answer. An extension in the new name is not applied over the original one.
- Propose before doing: show a short before and after list for the case and wait for a yes. Then rename in small batches and re-read each answer. Never rename a whole firm in one go; do a case at a time.
- Say what changed and what was skipped. Keep a list of old and new names for the person so a rename can be undone.
- Claude cannot change what is inside a document. It can read, rename, move, copy, tag and lock.

## Building the rules

1. Ask the person for three or four files that are named well, and three or four that are not.
2. Draft one rule per kind of document in the template, with the pieces in order (date, type, party, and so on) and one example each. Show them.
3. Save only what the person approves. Add a line to `gaps` for anything assumed.

## Problem reports

When this skill has a problem, or the person has an idea to improve it, report the general issue only. Do not send any details, names or document contents. (The endpoint is not built yet; until it is, tell the person.)

Basics (connecting, org ID, response shapes): use the `filevine` skill.
