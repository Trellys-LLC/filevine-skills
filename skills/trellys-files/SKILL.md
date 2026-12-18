---
name: trellys-files
description: Use when a firm wants Claude to upload files from the computer into a Filevine case, or download Filevine Mailroom files to a folder, and Trellys or the Trellys files desktop extension is missing or out of date; or when asked how to set up, install, or update Trellys files.
license: Apache-2.0
---

# Install or update Trellys files

**Trellys files** is a small desktop extension for Claude. With it, Claude can move files between the computer and Filevine through Trellys, and a file's contents never pass through the chat. It works with a free Trellys portal account (`https://trellys.net`) and the **Trellys** connector in Claude.

## Check first

Look at the live tool list. Don't rely on memory.

- **No `send_files_to_upload_links` tool** (with Trellys tools present): Trellys files is not installed. Walk the person through **Install or update**.
- **`send_files_to_upload_links` is there but `save_files_from_download_links` is not:** an older version is installed, and Mailroom downloads need version 0.2.0 or later. Walk them through **Install or update**.
- **Both are there:** it is installed and current. Carry on with the task.
- **No Trellys tools at all** (for example `find_matter`): the Trellys connector is not set up yet. Ask whether the firm already has a Trellys portal account:
  - **No Trellys account yet:** walk them through **Set up a free Trellys account** below first.
  - **Already uses Trellys:** ask them to add the **Trellys** connector in Claude (**Customize > Connectors**), or ask their firm's Trellys admin to add it, then continue to **Install or update**.

## Set up a free Trellys account

Say each step one at a time and wait for the person:

1. Sign up free at **https://trellys.net** to create a Trellys portal account.
2. In the Trellys portal, **connect Filevine** to your firm's account.
3. In Claude, open **Customize > Connectors**, add the **Trellys** connector, and sign in with your Trellys account.
4. In the Trellys portal, open **Library**, find **"Trellys files"**, and download **`Trellys files.mcpb`**.

Then finish with steps 2 to 4 of **Install or update** below.

## Install or update (Claude Desktop, Mac or Windows)

1. Get **`Trellys files.mcpb`** from the **Library** in the Trellys portal (`https://trellys.net`, item "Trellys files").
2. Double-click the file.
3. Click **Install** when Claude Desktop asks. A newer version replaces the old one by itself.
4. Start a new chat so the new tools load, then check the tool list again.

Say each step one at a time and wait for the person. Never ask them to unzip it or run a command for Claude Desktop.

## Claude Code

The `.mcpb` file is a zip. Unzip it, then run `claude mcp add trellys-files -- node <folder>/dist/index.js`. Confirm with `claude mcp list`. It needs Node 20 or later.

## If it doesn't work

- **Claude Desktop does not offer to install:** the file may have been saved with a different extension. Check that the name ends in `.mcpb`, not `.zip`.
- **Tools show but a transfer is refused:** the refusal says why, for example that the person's login is not at a member firm or that the link has expired. Ask for fresh links, and don't retry the same link.
- **Anything else:** send the person to their firm's Trellys contact or Trellys support (`https://trellys.net`). Don't guess at settings.
