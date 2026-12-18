# Filevine Skills

Free, open skills for working with [Filevine](https://www.filevine.com) from Claude. Made by Trellys.

## Install (about a minute)

1. **Easiest:** in Claude, open **Customize > Plugins**, choose **Add > Add marketplace**, and paste `Trellys-LLC/filevine-skills`. Then install the Filevine plugin and skip to step 3.
   **Or use the zip:** **Download [filevine-plugin.zip](https://github.com/Trellys-LLC/filevine-skills/raw/main/filevine-plugin.zip).** Do not unzip it.
2. In Claude, open **Customize > Plugins**, choose **Add > Upload plugin**, and upload that zip.
3. **Connect Filevine:** Customize > Connectors > Filevine > sign in.

That's it. Open a new chat and try one of these:

- "Learn how my Filevine is set up."
- "Build me a dashboard of open cases by phase."
- "What can Claude get from Filevine, and what can't it?"

Every firm sets up Filevine differently, so the first run takes a little while. Claude saves what it learns in one page called Filevine Models, so later chats start faster and you can share the page with your team.

**Claude Code (plugin):** run `/plugin marketplace add Trellys-LLC/filevine-skills`, then `/plugin install filevine@trellys-skills`. Turn on auto-update for the marketplace under `/plugin` > Marketplaces if you want new versions without asking.

**Claude Code (without the plugin):** say "Install the Filevine skill from https://github.com/Trellys-LLC/filevine-skills", or copy the folders in `skills/` into `~/.claude/skills/`. Claude Code cannot add Filevine by URL, but a Filevine connector from your claude.ai account appears there.

## Notes

- The plugin has eight skills: `filevine` (connect, what Filevine cannot give, reading data safely), `filevine-dashboards`, `trellys-files` (sign up free at trellys.net if needed, add the Trellys connector, and install or update the Trellys files desktop extension), `filevine-firm-model` (finding out and remembering how a firm has set up Filevine), `case-reenactment` (turn a vehicle-crash case's papers into a source-cited fact sheet, privacy-scrubbed summary, and honest reenactment video, or check an existing film before showing it outside the firm), and three housekeeping skills: `filevine-organize-files`, `filevine-file-emails` and `filevine-standardize-folders` (they show a table first, on a page where you tick what to change and say why you skip a line, and change files only after a yes; tried on a test case, not yet on a live firm). They are instructions only. No client data, no credentials.
- Filevine changes its connector over time. The skill says when it was last checked.
- `filevine-plugin.zip` is built from `.claude-plugin/plugin.json`, `skills/` and `LICENSE`. Rebuild it whenever any of them changes, and raise `version` in `plugin.json` on each release so Claude Code users receive it.
- Not affiliated with or endorsed by Filevine. Not legal advice.

License: Apache-2.0.
