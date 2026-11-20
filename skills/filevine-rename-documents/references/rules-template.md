# Rename rules template

Artifact `Filevine Rename Rules`, collection `rename`, one document per firm and one per document kind.

| Doc ID | Shape |
|---|---|
| `org_<orgId>` | `{orgId, firm, asOf, note, separator, dateFormat}` |
| `kind_<orgId>_<slug>` | `{orgId, kind, pattern: ["date","type","party"], example, appliesWhen, note}` |
| `gaps_<orgId>` | `{items: ["..."]}`: anything assumed or not yet agreed |

`pattern` lists the pieces in order. `appliesWhen` says in words how to tell this kind of document (for example, a letter from an insurer). `example` uses made-up values, never a real client or file.

Template starter for a new kind: `{kind: "", pattern: [], example: "", appliesWhen: "", note: ""}`.
