# Words

Each word has one meaning here. Filevine's own term is the name; the everyday word the firm uses is kept as a synonym. Filevine's terms are used as the connector uses them (`skills/filevine/references/data-shapes.md`).

| Word | Meaning | Filevine's term, where used | Everyday word |
|---|---|---|---|
| firm | The law firm using Filevine | `org`, the `header_x_fv_orgid` every call needs | firm |
| case | One matter the firm handles | `project`, the `projectId` parameter of `get_fv_app_Documents` | case |
| file | One stored item in a case: a scan, a letter, a photo | `document`, in `get_fv_app_Documents` and `patch_fv_app_Documents` | file |
| folder | A named place in a case that holds files and other folders | `folder`, `get_fv_app_Folders_list` (`folderId`, `parentId`, `isProtected`) | folder |
| tag | A label on a file | `hashtags`, the parameter of `patch_fv_app_Documents` (replaces all tags) | tag |
| rule | The firm's way to name, place or tag one kind of file | this skill's own word, stored in the rules artifact | rule |
| kind | A type of file the firm treats the same way (for example, a letter from an insurer) | this skill's own word (`kind_<orgId>_<slug>`) | type of file |
| table | The before and after list shown for one case | this skill's own word | list |
| undo list | The old name, old folder and old tags of every file changed | this skill's own word | undo list |
| no rule | A file that matches none of the firm's rules, listed with the reason and left as it is (lead's suggestion, not yet approved by Matt) | this skill's own word | no rule |
| left alone | A file the skill will not change: protected or archived folder, litigation hold, produced, Bates-numbered or on an exhibit list (lead's suggestion, not yet approved by Matt) | this skill's own word; `isProtected`, `isArchived` for folders | left alone |
| needs the attorney's yes | A left-alone file the firm's own attorney or office manager has said to include; the table then shows "included by <name>" (lead's suggestion, not yet approved by Matt) | this skill's own word | attorney's yes |

Where a Filevine word differs from the firm's (a firm says file, Filevine says document), the skill says file to the person and uses Filevine's word only in the call.
