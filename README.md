<div align="center">

<img src="media/icon.png" alt="AntiTox Code icon" width="96">

# AntiTox Code for VS Code *(v0.4.0)*

*Formerly Intelli for VS Code — use Antigravity, Claude Code, Codex and OpenCode in VS Code, or standalone in any browser without VS Code.*

[![Release](https://img.shields.io/github/v/release/Spidertox-Labs/Antitox-vscode-extension?style=flat-square&label=Release&color=B6FF3B&logo=github&logoColor=black)](https://github.com/Spidertox-Labs/Antitox-vscode-extension/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/Spidertox-Labs/Antitox-vscode-extension/total?style=flat-square&label=Downloads&color=7C3AED&logo=github&logoColor=white)](https://github.com/Spidertox-Labs/Antitox-vscode-extension/releases)
[![Browser Mode](https://img.shields.io/badge/Browser%20Mode-Node.js%2020%2B-339933?style=flat-square&logo=nodedotjs&logoColor=white)](#standalone-in-a-browser-no-vs-code-needed)
[![Go bridge](https://img.shields.io/badge/Bridge-Go-00ADD8?style=flat-square&logo=go&logoColor=white)](https://go.dev)
[![License](https://img.shields.io/badge/License-GPLv3-5B21B6?style=flat-square)](LICENSE)

<br>

[Website](https://antitox-code.pages.dev/) · [Marketplace](https://marketplace.visualstudio.com/items?itemName=spidertox.antitox-vscode-extension) · [Install](#install) · [Features](docs/guide/features.md) · [Browser version](docs/guide/browser.md) · [Reference](docs/guide/reference.md) · [Privacy](docs/guide/privacy.md) · [Android app](https://github.com/Spidertox-Labs/Antitox-Code)

<br>

[![VS Code Marketplace](https://img.shields.io/badge/VS%20Code-Marketplace-007ACC?style=for-the-badge)](https://marketplace.visualstudio.com/items?itemName=spidertox.antitox-vscode-extension)
[![Download VSIX & Web](https://img.shields.io/badge/Download-VSIX%20%26%20Web-B6FF3B?style=for-the-badge&logo=github&logoColor=black)](https://github.com/Spidertox-Labs/Antitox-vscode-extension/releases/latest)
[![Website](https://img.shields.io/badge/Antitox%20Code-Website-7C3AED?style=for-the-badge&logo=googlechrome&logoColor=white)](https://antitox-code.pages.dev/)
[![Android App](https://img.shields.io/badge/Android%20App-Antitox%20Code-3DDC84?style=for-the-badge&logo=android&logoColor=white)](https://github.com/Spidertox-Labs/Antitox-Code)
[![Discord](https://img.shields.io/badge/Discord-Join%20Community-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.gg/TvtxRqtPv)
[![Telegram](https://img.shields.io/badge/Telegram-Announcements-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/spidertoxlabs)

</div>

![AntiTox Code in VS Code: a chat about the open file](media/screenshots/vscode-chat.png)

---

## Downloads

<div align="center">

<p><strong><!-- downloads-total -->183<!-- /downloads-total --> total downloads · VSIX &amp; Standalone Web</strong><br>
<sub>All builds include the embedded Go bridge · Zero telemetry · Licensed under GPL-3.0</sub></p>

![Antitox Code for VS Code downloads by release](docs/readme/downloads.svg)

</div>

---

## Install

### In VS Code

Install directly from the **[VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=spidertox.antitox-vscode-extension)**, search **AntiTox Code** *(or **Intelli**)* in the Extensions view, or run:

```sh
code --install-extension spidertox.antitox-vscode-extension
```

For VSCodium, Cursor or Windsurf, grab the `.vsix` from [GitHub Releases](https://github.com/Spidertox-Labs/Antitox-vscode-extension/releases/latest) or check [Open VSX](https://open-vsx.org/extension/spidertox/antitox-vscode-extension).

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
| **SpiderTox Labs** | [spidertox-labs.pages.dev](https://spidertox-labs.pages.dev) · [Wiki](https://spidertox-labs.pages.dev/wiki) · [Linktree](https://linktr.ee/spidertox) |
| **SOCA (Computer-Use Agent)** | [spidertox/SOCA](https://github.com/spidertox/SOCA) |
| **Antitox Browser Bridge (Chrome Extension)** | [Spidertox-Labs/Antitox-browser-extension](https://github.com/Spidertox-Labs/Antitox-browser-extension) |
| **AntiTox Code Plugins** | [Spidertox-Labs/Antitox-Code-plugins](https://github.com/Spidertox-Labs/Antitox-Code-plugins) |
| **AntiTox Code Pets** | [Spidertox-Labs/Antitox-Code-pets](https://github.com/Spidertox-Labs/Antitox-Code-pets) |
| **Antitox Languages** | [Spidertox-Labs/Antitox-languages](https://github.com/Spidertox-Labs/Antitox-languages) |
| **Antitox Mini Apps** | [Spidertox-Labs/Antitox-mini-apps](https://github.com/Spidertox-Labs/Antitox-mini-apps) |

## Privacy & License

Everything runs locally on your machine with zero telemetry. Licensed under [GNU GPL-3.0](LICENSE).

**Community:** [Show HN](https://news.ycombinator.com/item?id=51098777) · [Discord](https://discord.gg/TvtxRqtPv) · [Telegram](https://t.me/spidertoxlabs) · [X](https://x.com/Krishna_slxy) · [Instagram](https://instagram.com/krx.builds) · [Reddit](https://www.reddit.com/user/spidertox) · [Peerlist](https://peerlist.io/spidertox/project/antitox-code) · [HackerNoon](https://hackernoon.com/u/spidertox) · [InfoQ](https://www.infoq.com/profile/KRISHNA-KR.1/) · [AlternativeTo](https://alternativeto.net/user/spidertox/)
**Articles:** [Medium](https://medium.com/@arya6_57531/antitox-code-ai-coding-agents-on-an-android-phone-by-krishna-0514c45e29c0) · [WordPress](https://spidertoxlabs.wordpress.com/2026/12/30/antitox-code-ai-coding-agents-on-an-android-phone-by-krishna/) · [Substack](https://spidertoxlabs.substack.com/p/antitox-code-ai-coding-agents-on) · [Tumblr](https://www.tumblr.com/spidertoxlabs/837443056942923776/antitox-code-ai-coding-agents-on-an-android) · [Ghost](https://spidertox-labs.ghost.io/antitox-code-ai-coding-agents-on-an-android-phone-by-krishna/)
