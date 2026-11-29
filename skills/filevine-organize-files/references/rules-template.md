# Organize rules template

Artifact `Filevine Organize Rules`, collection `organize`, one document per firm and one per file kind.

| Doc ID | Shape |
|---|---|
| `org_<orgId>` | `{orgId, firm, asOf, note, separator, dateFormat}` |
| `kind_<orgId>_<slug>` | `{orgId, kind, pattern: ["date","type","party"], example, appliesWhen, folder, tags: [], note}` |
| `gaps_<orgId>` | `{items: ["..."]}`: anything assumed or not yet agreed |

`pattern` lists the name pieces in order. `appliesWhen` says in words how to tell this kind of file (for example, a letter from an insurer). `folder` says in words which folder it goes in (a folder name for the firm's standard folders, such as "Correspondence"); leave it empty to leave the file where it is. `tags` is the full list of tags the kind carries; empty means leave tags alone. `example` uses made-up values, never a real client or file.

Template starter for a new kind: `{kind: "", pattern: [], example: "", appliesWhen: "", folder: "", tags: [], note: ""}`.

## Undo artifact

Separate artifact `Filevine Organize Undo`, collection `undo`, private to the person. Doc `batch_<date>_<n>`: `{caseId, approvedBy, approvedAt, files: [{fileId, oldName, oldFolderId, oldTags: [], newName, newFolderId, newTags: []}]}`. It holds real file names; never copy it into the rules artifact and never send it anywhere.
