# Organize rules template

Artifact `Filevine Organize Rules`, collection `organize`, one document per firm and one per file kind.

| Doc ID | Shape |
|---|---|
| `org_<orgId>` | `{orgId, firm, asOf, separator, dateFormat, approvers: ["attorney", "office manager"]}` |
| `kind_<orgId>_<slug>` | `{orgId, kind, pattern: ["date","type","party"], example, appliesWhen, folder, tags: [], notes: [{reason, learnedAt}]}` |
| `folders_<orgId>` | `{folders: [{name, parent, appliesWhen}], notes: [{reason, learnedAt}]}`: the firm's standard folders |
| `gaps_<orgId>` | `{items: ["..."]}`: anything assumed or not yet agreed |

`pattern` lists the name pieces in order. `appliesWhen` says in words how to tell this kind of file. `folder` says in words which folder (empty: leave it). `tags` is the full list the kind carries (empty: leave tags alone). `notes` hold reasons people gave for skipping a line. `example` uses made-up values, never a real client or file.
