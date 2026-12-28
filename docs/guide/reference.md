[← AntiTox Code for PC](../../README.md) · [Features](features.md) · [Browser version](browser.md) · [Reference](reference.md) · [Privacy](privacy.md)

# Reference

## Getting started in VS Code

1. Install Intelli from the [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=spidertox.intelli-vscode-extension) or [Open VSX](https://open-vsx.org/extension/spidertox/intelli-vscode-extension).
2. Install at least one agent CLI: `agy`, `claude`, `codex` or `opencode` (or use *Install* in Intelli's settings).
3. Click the **Intelli** icon in the activity bar.
4. Pick the agents you want to use, then sign in to each one in its own CLI or from its *Account & CLI* page.
   A short security review comes once, after that: what agents can do on your computer and how to stay safe.
5. Start a chat. Pick the project folder, model and agent, then type.

Intelli starts its local bridge automatically. All VS Code windows share one bridge, so chats keep running while you
switch windows.

## Commands

| Command | Default key |
|---|---|
| Intelli: New Chat | `Ctrl+Alt+N` / `Cmd+Alt+N` (chat focused) |
| Intelli: Focus Chat Input | `Ctrl+Alt+G` / `Cmd+Alt+G` |
| Intelli: Add Selection to Intelli Chat | `Ctrl+Alt+K` / `Cmd+Alt+K` (editor focused) |
| Intelli: Add to Intelli Chat | explorer / editor / tab context menu |
| Intelli: Open This Chat in an Editor Tab | |
| Intelli: Restart Bridge | |
| Intelli: Show Logs | |

## VS Code settings

Almost everything is configured inside Intelli. Only the local ports and the default agent are VS Code settings:

| Setting | Default | What it is |
|---|---|---|
| `intelli.bridgePort` | `1244` | Port of Intelli's local bridge (`127.0.0.1`) |
| `intelli.hubPort` | `1245` | Port of the Antigravity hub the bridge starts |
| `intelli.mcpPort` | `1246` | Port of the built-in MCP servers |
| `intelli.defaultAgent` | `AGY` | Agent picked for a new chat |

## Platforms

Bridge binaries are included for **Linux** (x64, arm64), **macOS** (Intel, Apple silicon) and **Windows** (x64).
32-bit systems are not supported.

Intelli is developed and tested mostly on Linux. The Chrome extension's native connection works on Linux and macOS;
on Windows it uses a named pipe and the registry, and has not been tested on a Windows PC yet.

## Known limitations

- No voice (Jarvis voice and dictation are phone-only).
- Antigravity cloud agents are not shown.
- The phone app's terminal MCP and Android-only tools are not part of the desktop version.
- With several VS Code windows open, the first window runs the built-in MCP servers, Jarvis, plugins, the browser
  link and Teams (members' turns and routines) for all of them.
- Routines run only while VS Code is open. There are no system notifications.
- DeepSeek Harness, the app's fifth agent, is not in the desktop version.
- *Connect phone* is tested on Linux. On macOS and Windows it is written for them (the SSH key file, the admin prompt,
  the Wi-Fi announcement) but not tested on a real PC yet; if the phone does not list the PC, type the address shown in
  *Settings → Connect phone*.

## Troubleshooting

- **An agent shows as unavailable:** open *Settings → that agent → Account & CLI*. It shows whether the CLI was
  found, its version and sign-in state, and offers Install / Sign in.
- **Nothing loads:** run **Intelli: Show Logs**, then **Intelli: Restart Bridge**.
- **A port is taken:** change `intelli.bridgePort`, `intelli.hubPort` or `intelli.mcpPort`, then restart the bridge.

## Related projects

Intelli comes in three parts that link to each other:

| Project | What it is | Repository |
|---|---|---|
| **Intelli** (Android app) | The coding agents, a Linux terminal, an editor and a browser on your phone. With **Connect to PC** it also uses the agents of a PC that runs AntiTox Code for VS Code. | [Spidertox-Labs/Antitox-Code](https://github.com/Spidertox-Labs/Antitox-Code) |
| **AntiTox Code for PC** | The same agents and chat on your computer: a VS Code extension, or in your browser without VS Code. Its **Connect phone** lets the app on your phone use them. | [Spidertox-Labs/Antitox-vscode-extension](https://github.com/Spidertox-Labs/Antitox-vscode-extension) · install: [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=spidertox.intelli-vscode-extension), [Open VSX](https://open-vsx.org/extension/spidertox/intelli-vscode-extension) |
| **Antitox Browser Bridge** (Chrome extension) | Lets agents in AntiTox Code for VS Code use your real Chrome. Not needed by the Android app, which has its own browser. | [Spidertox-Labs/Antitox-browser-extension](https://github.com/Spidertox-Labs/Antitox-browser-extension) · install: [Chrome Web Store](https://chromewebstore.google.com/detail/intelli-browser-bridge/kbdjcdlfeoijcchepbldpldeaeijgibi) (or *Load unpacked* from AntiTox Code for VS Code) |

## Links

- Intelli Android app: <https://github.com/Spidertox-Labs/Antitox-Code>
- This project's source and issues: <https://github.com/Spidertox-Labs/Antitox-vscode-extension>
- Install: [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=spidertox.intelli-vscode-extension) · [Open VSX](https://open-vsx.org/extension/spidertox/intelli-vscode-extension)
- Antitox Browser Bridge (Chrome extension): <https://github.com/Spidertox-Labs/Antitox-browser-extension>
- For reviewers and contributors:
  - [ARCHITECTURE.md](../../ARCHITECTURE.md): how it works and where everything is.
  - [BUILDING.md](../../BUILDING.md): how to build and package it.
