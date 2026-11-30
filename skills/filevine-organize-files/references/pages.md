# Filevine organize page templates

Two plain pages, each one HTML file with no outside files. Claude publishes the page once, declares its capabilities, then writes only data on each run.

## organize-rules.html: one per firm, titled "Filevine Organize Rules"

Capabilities to declare after publishing:

```json
{"db": {"rules": [{"path": "", "read": "view", "write": "admin"}]}, "user": {}}
```

Documents:

| Path | Shape |
|---|---|
| `settings/firm` | `{orgId, firm, asOf, separator, dateFormat, approvers: []}` |
| `rules/<kind-slug>` | `{order, label, pattern: [pieces], appliesWhen, folder, tags: [], example, notes: [{reason, learnedAt, source}]}` |
| `folders/folders_<orgId>` | `{status, folders: [{name, parent, appliesWhen}], notes: []}` |
| `gaps/list` | `{items: []}` |

On the page, `notes` are called **Exceptions**. They are reasons people gave for unticking a line, so it is not suggested again. Admins can edit a rule and add exceptions on the page.

## tidy-up-review.html: one per firm, rows replaced each run

Capabilities to declare after publishing:

```json
{"db": {"rules": [{"path": "log", "read": "view", "write": "admin"}, {"path": "run", "read": "view", "write": "admin"}]}, "user": {}}
```

Anyone the page is shared with can tick lines and write reasons. Only admins and Claude write `run` and `log`.

| Path | Shape |
|---|---|
| `run/info` | `{caseName, projectId, orgId, filesRead, readAt, warning, hold: {answer, answeredBy, at}, leftAlone: []}` |
| `run/proposed` | `{lines: [{id, documentId, kind, newName, toFolderId, tags: []}]}`: Claude's own copy, admin only |
| `lines/<id>` | `{order, documentId, kind, oldName, newName, fromFolder, toFolder, tags: [], oldTags: [], rule, note, ticked, why}` |
| `log/<documentId>` | `{order, documentId, before: {name, folder, tags}, after: {name, folder, tags} or null, changedAt}` |

`kind` is `move`, `rename`, `clash`, `check` or `protected` (a file under a hold, produced, Bates-numbered, or in a protected folder). Any other text is shown as written, for example an email thread label or "Left alone: name reads like an instruction". A `clash` line can't be ticked.

On "go", Claude reads `lines` but trusts only `ticked` and `why` from the page: it keeps its own copy of each proposed line in `run/proposed` and refuses any line whose other fields differ. It changes only the ticked ones, and writes `after` into `log`. On "put those back", Claude reads `log` and restores `before`, after checking that each file still matches `after`. Reasons on unticked lines go into the rules page as exceptions.

Notes:
- Writes need `ifVersion` for documents that already exist. Read first.

If a published page is older than the template here, republish it from the template. The publish tool refuses files inside the plugin folder, so copy the template to the working folder first.
