---
name: trellys-files
description: Use when a firm that uses Trellys wants Claude to upload files from the computer into a Filevine case, or download Filevine Mailroom files to a folder, and the Trellys files desktop extension is missing or out of date; or when asked how to install or update Trellys files.
license: Apache-2.0
---

# Install or update Trellys files

**Trellys files** is a small desktop extension for Claude. With it, Claude can move files between the computer and Filevine through Trellys, and a file's contents never pass through the chat. It works only for firms that use Trellys and have the **Trellys** connector added in Claude.

## Check first

Look at the live tool list. Don't rely on memory.

- **No `send_files_to_upload_links` tool:** Trellys files is not installed. Walk the person through installing it.
- **`send_files_to_upload_links` is there but `save_files_from_download_links` is not:** an older version is installed, and Mailroom downloads need version 0.2.0 or later. Walk them through updating.
- **Both are there:** it is installed and current. Carry on with the task.
- **No Trellys tools at all** (for example `find_matter`): the Trellys connector itself is missing. Ask the firm's Trellys admin to add it first, and stop there.

## Install or update (Claude Desktop, Mac or Windows)

1. Get **`Trellys files.mcpb`** from the **Library** in the Trellys portal (item "Trellys files").
2. Double-click the file.
3. Click **Install** when Claude Desktop asks. A newer version replaces the old one by itself.
4. Start a new chat so the new tools load, then check the tool list again.

Say each step one at a time and wait for the person. Never ask them to unzip it, run a command or sign in to anything for this.

## Claude Code

The `.mcpb` file is a zip. Unzip it, then run `claude mcp add trellys-files -- node <folder>/dist/index.js`. Confirm with `claude mcp list`. It needs Node 20 or later.

## If it doesn't work

- **Claude Desktop does not offer to install:** the file may have been saved with a different extension. Check that the name ends in `.mcpb`, not `.zip`.
- **Tools show but a transfer is refused:** the refusal says why, for example that the person's login is not at a member firm or that the link has expired. Ask for fresh links, and don't retry the same link.
- **Anything else:** send the person to their firm's Trellys contact. Don't guess at settings.
