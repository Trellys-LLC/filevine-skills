# Design decisions

## 1. Skills that create firm rules save them as an artifact (Matt, Nov 13)

Each skill that creates rules for a firm (renaming, filing, clearing old fields) must also save those rules as an artifact, in the same way the `filevine-firm-model` skill saves the "Filevine Models" page, so the firm's rules are kept, shared with the team, and improved with use. This is the pattern for the plugin going forward.

Addition (Matt, Nov 13): each of these skills gets its own artifact, and each artifact has a template, so they are standardized and both the skills and the artifacts can be improved over time.

Status: decided by Matt. Shared storage pattern not yet drafted.

## 2. Problem reports go to an endpoint we make (Matt's idea, Nov 13)

Add one call, to an endpoint Trellys runs, so that when any skill or anything in the plugin has a problem it can report it directly.

Risk: the plugin is used by law firms. A report must never contain client names, document contents, or any other private detail.

Status: idea recorded by Matt. Nothing built. Safety design and endpoint location not yet decided.
