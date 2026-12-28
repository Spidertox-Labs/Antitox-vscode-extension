<div align="center">

<img src="media/icon.png" alt="AntiTox Code icon" width="96">

# AntiTox Code for VS Code *(v0.4.0)*

*Formerly Intelli for VS Code — use Antigravity, Claude Code, Codex and OpenCode in VS Code, or standalone in any browser without VS Code.*

[![VS Code Marketplace](https://img.shields.io/visual-studio-marketplace/v/spidertox.intelli-vscode-extension?style=flat-square&label=VS%20Code&logo=visualstudiocode&logoColor=white)](https://marketplace.visualstudio.com/items?itemName=spidertox.intelli-vscode-extension)
[![Open VSX](https://img.shields.io/open-vsx/v/spidertox/intelli-vscode-extension?style=flat-square&label=Open%20VSX)](https://open-vsx.org/extension/spidertox/intelli-vscode-extension)
[![License](https://img.shields.io/badge/License-GPLv3-blue?style=flat-square)](LICENSE)
[![Discord](https://img.shields.io/badge/Discord-Join-5865F2?style=flat-square&logo=discord&logoColor=white)](https://discord.gg/TvtxRqtPv)
[![Telegram](https://img.shields.io/badge/Telegram-Updates-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/spidertoxlabs)

[Website](https://antitox-code.pages.dev/) · [Install](#install) · [Features](docs/guide/features.md) · [Browser version](docs/guide/browser.md) · [Reference](docs/guide/reference.md) · [Privacy](docs/guide/privacy.md) · [Android app](https://github.com/Spidertox-Labs/Antitox-Code)

</div>

![AntiTox Code in VS Code: a chat about the open file](media/screenshots/vscode-chat.png)

---

## Install

### In VS Code

Search **AntiTox Code** *(or **Intelli**)* in the Extensions view, or install from the [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=spidertox.intelli-vscode-extension) / [Open VSX](https://open-vsx.org/extension/spidertox/intelli-vscode-extension) (VSCodium, Cursor, Windsurf).

### Standalone in a Browser (No VS Code Needed)

Requires **Node.js 20+**. Linux / macOS / Termux:

```sh
curl -fsSL https://raw.githubusercontent.com/Spidertox-Labs/Antitox-vscode-extension/main/install-web.sh | sh
```

Windows (PowerShell):

```powershell
irm https://raw.githubusercontent.com/Spidertox-Labs/Antitox-vscode-extension/main/install-web.ps1 | iex
```

More details: [docs/guide/browser.md](docs/guide/browser.md).

---

## What's New in v0.4.0

- **Standalone Browser Web Mode** — run the full workspace in any browser without VS Code (file explorer with Git colors, editor/create/edit, Git committer/push/pull, integrated terminals, Nerd Font support, multi-screen layout, Termux support).
- **Teams** — AI team members with DMs, group chats, mailbox, tasks/reviews/reports, feedback/lessons/Undo, safety & "Needs you" checks, routines, and templates/import/export.
- **Pets** — companion pets watching your chats, wired to [Spidertox-Labs/Antitox-Code-pets](https://github.com/Spidertox-Labs/Antitox-Code-pets) (`intelli-pet-index`).
- **Voice Call** — Antigravity voice call support.
- **App Parity & Polish** — upgraded tool cards (pictures, file paths, line numbers, folding, diffs), inline sign-in from chat, Settings search, app text size, security review, Antigravity WebSocket hub switch, custom manager avatar, full-command approval safety check, Connect to PC & Claude subagent fixes, Browser MCP connect fix, and `chat_title` rendering truncation fix.
- **Embedded Go Bridge** — synced with `Spidertox-Labs/Antitox-Code/agy_ide_bridge` (self-contained inside `bridge/`).

---

## Related Projects

| Project | Repository |
| --- | --- |
| **AntiTox Code (Android App)** | [Spidertox-Labs/Antitox-Code](https://github.com/Spidertox-Labs/Antitox-Code) |
| **AntiTox Code Website** | [https://antitox-code.pages.dev/](https://antitox-code.pages.dev/) |
| **Antitox Browser Bridge (Chrome Extension)** | [Spidertox-Labs/Antitox-browser-extension](https://github.com/Spidertox-Labs/Antitox-browser-extension) |
| **AntiTox Code Plugins** | [Spidertox-Labs/Antitox-Code-plugins](https://github.com/Spidertox-Labs/Antitox-Code-plugins) |
| **AntiTox Code Pets** | [Spidertox-Labs/Antitox-Code-pets](https://github.com/Spidertox-Labs/Antitox-Code-pets) |
| **Antitox Languages** | [Spidertox-Labs/Antitox-languages](https://github.com/Spidertox-Labs/Antitox-languages) |
| **Antitox Mini Apps** | [Spidertox-Labs/Antitox-mini-apps](https://github.com/Spidertox-Labs/Antitox-mini-apps) |

## Privacy & License

Everything runs locally on your machine with zero telemetry. Licensed under [GNU GPL-3.0](LICENSE).
