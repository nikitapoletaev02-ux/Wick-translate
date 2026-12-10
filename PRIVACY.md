# Privacy policy

**Effective:** 10 December 2026 (updated for AI assistants) · **Applies to:** Wick-translate for Windows, macOS and Linux, every version and every way of
getting it (installer, portable archive or source code).

Wick-translate works entirely on your computer. It has no accounts, no telemetry, no analytics, no ads and no crash
reporting. It never sends your files, their names or anything about them anywhere, and it doesn't collect, sell or
share personal information. The Wick-translate repository maintainer receives no telemetry or file contents from the app. (If you connect it to an AI
assistant, what it tells the assistant is part of your conversation: see [AI assistants](#ai-assistants-mcp).)

## What stays on your computer

Wick-translate keeps its files in `%LOCALAPPDATA%\Wick-translate` on Windows, `~/Library/Application Support/Wick-translate` on macOS and `~/.local/share/wick-translate` on Linux. On Windows, Qt stores application settings under `HKEY_CURRENT_USER\Software\Wick-translate\Wick-translate`:

| What | Why | Contains |
|---|---|---|
| Settings and presets | So your choices are remembered | Your choices |
| History | So compressions can be undone | Paths and sizes of the files that were changed, and where their originals went |
| Log | To help you find out what went wrong | What each run did, errors, file paths |
| Caches | Speed (e.g. which encoders work on your graphics card) | Technical details only |
| Downloaded tools | Only if you ask for them (Pandoc) | The tool itself |

None of it leaves your computer unless you send it yourself: **Copy diagnostics** (Settings) puts versions, the
encoders found and the latest log lines on your clipboard, and you decide where to paste them.

You control it: History can be turned off or limited in Settings, and uninstalling asks whether to delete all of
it. You can also delete the folder yourself at any time.

## When Wick-translate goes online

Only for these, and never with anything about your files:

* **Checking for a newer version.** Weekly by default; whenever you open it, monthly, or never (Settings → About,
  or in the installer). It's one anonymous request to the Wick-translate repository's GitHub releases. Nothing is downloaded or
  installed by itself.
* **Downloading Pandoc**, only when you convert a document that needs it and only after you agree. It comes from
  Pandoc's own release page on GitHub, a fixed version checked against its SHA-256 fingerprint.

Like any website, GitHub sees your IP address and the request; its own
[privacy statement](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement) applies.
Links opened by Wick-translate (GitHub and the websites of included components) open in your web browser, where those sites' own privacy policies apply.

## AI assistants (MCP)

If you connect Wick-translate to an AI assistant (for example, the Claude Desktop extension or `Wick-translate.exe mcp`), the assistant can ask it to plan, compress or undo files only in folders you chose and only with your approval for each change. Wick-translate itself still sends nothing anywhere. What it answers the assistant (the paths, names
and sizes of the files involved, the folders you allowed, your past runs there) becomes part of your
conversation, so it goes wherever your AI app sends conversations, under that app's privacy policy (for Claude:
[Anthropic's privacy policy](https://www.anthropic.com/legal/privacy)). Wick-translate doesn't keep anything from the
conversation: its log notes which tool ran, not what was asked. Details: [docs/mcp.md](docs/mcp.md).

## Windows features

On Windows, Wick-translate uses the operating system's own features: notifications (shown by Windows, following your
notification and Do Not Disturb settings), File Explorer's thumbnails, the taskbar, and, if installed, the
*Everything* search app to find files faster. These stay on your computer.

## Children

Wick-translate doesn't collect personal information from anyone, including children.

## Security

Everything Wick-translate keeps is stored in your own user folder, protected by your Windows account. Updates and
downloads use HTTPS. To report a security problem, see [SECURITY.md](SECURITY.md).

## Changes and contact

Changes to this policy are published here, with the date above; the full history is in this repository. Questions or privacy reports: use [GitHub Issues](https://github.com/nikitapoletaev02-ux/Wick-translate/issues).
