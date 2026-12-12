# 04. If it won't install: Snaper

**5 minutes · a fallback path**

---

## When you need this

OpenCode won't install or won't start, and the workshop time is running. This is
not a failure — it's a normal situation, and it has two ways out.

**Snaper** is an AI agent with a graphical interface: it works with files, runs
commands, installs programs. It installs with a double click, no terminal.

Website: [snaper.ru](https://snaper.ru)

---

## Way out 1. Let Snaper install OpenCode for you

The fastest path: don't give up on OpenCode, hand the installation to an agent
whose installation definitely works. You don't need a terminal — Snaper runs the
commands.

**Step 1. Install Snaper.** Download the build for your system and launch it:

- **Windows:** `Snaper-...-amd64-installer.exe`. SmartScreen will say "Windows
  protected your PC" — that is normal, the installer has no paid certificate:
  "More info" → "Run anyway". No administrator rights needed.
- **macOS:** `Snaper-...-universal.dmg`, drag it to Applications, then
  **right-click → "Open"** (a plain double click will refuse). If there is no
  "Open" button: System Settings → Privacy & Security → "Open Anyway".
- **Linux:** `.AppImage` — `chmod +x Snaper-*.AppImage` and run it.

Sign in with the code from the email.

**Step 2. Give it access to commands.** Settings → Access → **"Full access"**:
files, commands, installing programs. Without this Snaper cannot install
anything — it will just write you instructions.

Keep the **"Ask for confirmation"** checkbox on: you will see every command
before it runs. That is convenient and safe — and it also shows what actually
happens during installation.

{{shot:snaper}}

**Step 3. Open a folder.** In the sidebar "open folder" → pick `~/edu`
(or create an empty one). The agent works inside the selected folder.

**Step 4. The prompt.** Copy it in full, substituting your system:

```text
Install OpenCode CLI on this computer.
System: macOS (Apple Silicon) / macOS (Intel) / Windows / Linux — pick one.

Order of work:
1. First show the command you will use and explain it in one line.
2. Run it.
3. Check the result with: opencode --version
4. If something is missing (Node.js, Homebrew, PATH, permissions) — say
   exactly what, and install that too.
5. If the script install fails, use the standalone binary from
   https://opencode.ai/update/api/latest/cli/opencode/ for my system.

At the end show the output of opencode --version.
```

**Step 5. Check.** Snaper shows the command output. If a version is printed,
OpenCode is installed — go back to topic 02: launch, `/connect`, pick a model.

> **Why this works.** Installing OpenCode is the same three commands you would
> type by hand. The only difference is who types them. Snaper with full access
> does it for you, and you see every step in the cards.

---

## Way out 2. Just work in Snaper

If that did not work either — don't waste time, work in Snaper directly. It can
do everything the workshop needs: read files in a folder, edit them, run a local
server, open the result.

1. Settings → Access → **"Full access"** (or "Internet and files" if you do not
   need commands).
2. Settings → Models → pick a model.
3. "Open folder" → the same project folder you would have used with OpenCode.
4. Set the task in plain words — as in topic 07.

Everything else matches: folder, git, `AGENTS.md`, checking in the browser.
Different buttons — same method.

---

## What stays the same

The main thing: **changing the tool doesn't change the method.**

| Stays | Changes |
| --- | --- |
| one folder — one project | where you press buttons |
| git and commits at every step | the syntax of calling the agent |
| `AGENTS.md` as project memory | the look of the interface |
| checking the result in the browser | — |

That's why all topics 05 through 13 work in OpenCode, in Snaper, in Claude
Code, and in Cursor. The difference is in the buttons, not in the approach.

---

## If this doesn't work either

Three options, in increasing order of effort:

1. **Work in pairs.** Sit next to a neighbor who has already installed it and do
   the steps together. The method matters more than your personal terminal.
2. **A browser agent.** [web.snaper.ru](https://web.snaper.ru/) — the same logic
   without installing, but files live in a sandbox on the server, not on your
   disk. Fine for practice at the workshop, not for your own folder.
3. **At home.** All workshop materials are here, you'll go through the steps
   after the workshop — nothing will be lost.

---

## Checklist

- [ ] Snaper is installed, the email code worked
- [ ] Settings → Access is set to "Full access", confirmation stays on
- [ ] I know the prompt that asks Snaper to install OpenCode
- [ ] It's clear that Snaper is not a "permanent replacement" but a workaround
