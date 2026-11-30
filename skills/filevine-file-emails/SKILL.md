---
name: filevine-file-emails
description: Use when the request is about emails (.eml, .msg) that sit in the wrong place in Filevine (loose in a case's root folder, or in the wrong folder) filed into the right case folder, named and tagged by the firm's rules.
license: Apache-2.0
---

# File emails

This skill is guidance. You do the work with Filevine's own tools, and only after the person says yes.

An email already saved in Filevine is a file like any other. Filing it is the same job as `filevine-organize-files`: use that skill's rules, table, protected-file limits, clash check and one-file-at-a-time changes. This skill adds only what is special about emails.

## What is different

- **Find them** among a case's files by extension (`.eml`, `.msg`) and by names that look like subjects, in the case's root folder or a catch-all folder. Skip protected or archived folders and emails already in the right folder; the same protected-file limits as `filevine-organize-files` apply. Use `get_fv_app_Documents` with `requestedFields`.
- **Do not send, draft or fetch email.** The connector cannot send email, and this skill does not pull new mail into Filevine. Check the live tool list before saying what is possible; if Filevine has an email tool, use only what it lists.
- **Do not read inside emails** until the connector's content call has been checked. Classify from the name, extension, folder and tags. If that is not enough to place an email, list it "needs check" and leave it.
- **Rules:** the firm's naming map (`Filevine Organize Rules`) should have a kind for emails: name pieces (for example date, who, subject), the folder (usually "Correspondence"), and tags. If the case has no folder for them (such as Correspondence), suggest `filevine-standardize-folders` first. If it has no email rule, build one with the person first from three or four emails they consider filed well.
- **Keep the thread together.** Show emails with the same subject as one group in the table, so a person skips or approves them together.

Everything else (ask about holds, the table with a box per line, the full tag list, put back, plain words): follow `filevine-organize-files`.
