# 03. Installation on any platform

**10 minutes · a reference, not a lecture**

---

## First, open a terminal

The terminal is the window where you type commands. OpenCode lives there too,
so the first thing to sort out is where that window is on your machine.

**macOS**

`⌘ + Space`, type `Terminal`, press Enter. Or Finder → Applications → Utilities →
Terminal. The built-in one is enough; iTerm2 only if you already use it.

**Windows**

This is where two similar windows get mixed up — and it is the main reason
installation "does not work":

| Window | What it looks like | What it is for |
| --- | --- | --- |
| **PowerShell** | blue background, prompt `PS C:\>` | this is our window today |
| **cmd** | black window, `C:\>` | not suitable: the commands from this workshop do not work there |

How to open it:

1. Right-click the Start button → **Windows PowerShell**.
2. Or press `Win + X` → **Windows PowerShell** or **Terminal** (Windows 11).
3. In Windows Terminal open the **PowerShell** tab, not Ubuntu.

To check you are in the right window: the prompt starts with `PS`, for example
`PS C:\Users\You>`. If you see just `C:\>`, that is `cmd` — close it and open
PowerShell.

> **About WSL.** The OpenCode documentation lists WSL — Ubuntu inside Windows —
> as the first path for Windows. It is the right path if you plan to work on
> Windows seriously and permanently. At this workshop we do **not** use it: it is
> one more layer of installation, its own file system, and half an hour of
> explanation, while we have two hours. We install the ordinary Windows binary,
> which runs without WSL. Come back to WSL at home when you want to — the bottom
> of this page shows how.

**Linux**

`Ctrl + Alt + T` in most distributions, or "Terminal" in the menu.

**How to paste commands**

`Ctrl + V` does not work in a terminal — it types `^V`. Paste like this:

| System | Paste |
| --- | --- |
| macOS | `⌘ + V` |
| PowerShell, Ubuntu | right-click with the mouse or `Ctrl + Shift + V` |

To check you are in the right window, type `echo $SHELL` — the answer looks like
`/bin/zsh` or `/bin/bash`. In PowerShell the same command gives no answer: it is a
different shell, and that is fine — the binary install does not need it.

---

## macOS

**Apple Silicon (M1–M4):**

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

**Intel:**

Install the standalone binary for your architecture:

```bash
# Intel x64
curl -LO https://opencode.ai/update/api/latest/cli/opencode/opencode-darwin-x64.zip
unzip opencode-darwin-x64.zip
sudo mv opencode /usr/local/bin/
```

**Requirements:** macOS 12+, Intel Mac — a Sandy Bridge processor or newer (AVX).

---

## Windows

Windows package managers are not supported for OpenCode, so we install the
binary by hand. That is five minutes and no WSL.

1. Download the archive for your architecture — usually x64:
   [opencode-windows-x64.zip](https://opencode.ai/update/api/latest/cli/opencode/opencode-windows-x64.zip).
   For ARM laptops — `opencode-windows-arm64.zip`, for an older CPU without
   AVX2 — `opencode-windows-x64-baseline.zip`.
2. Unpack it into `C:\tools\opencode` (create the folder yourself).
3. Add that folder to `PATH`: Settings → search "Environment Variables" →
   "Edit environment variables for your account" → `Path` → "Edit" → "New" →
   `C:\tools\opencode` → OK in every window.
4. **Close PowerShell and open it again** — otherwise `PATH` is not picked up.
5. Check:

```powershell
opencode --version
```

If the command is not found, it is almost always one of two things: the window
was not restarted, or there is a typo in `PATH`. Tell the instructor, we will
sort it out on the spot.

### If you really want WSL

Not for the workshop — for later, when you work on Windows permanently.
WSL is Ubuntu inside Windows: the same Linux install command, `bash`, `grep`,
normal paths. The catch is its own rules: keep files inside Ubuntu
(`~/projects`), not on drive `C:`, or everything becomes noticeably slower.

```powershell
wsl --install
```

Run it **as administrator**, then reboot. Ubuntu appears in the Start menu; the
first launch asks for a username and password (the password is not shown while
you type — that is normal). Then install as on Linux:

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

---

## Linux

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

For systems on musl (Alpine):

```bash
curl -LO https://opencode.ai/update/api/latest/cli/opencode/opencode-linux-x64-musl.tar.gz
tar -xzf opencode-linux-x64-musl.tar.gz
sudo mv opencode /usr/local/bin/
```

---

## Hardware requirements

| Parameter | Minimum |
| --- | --- |
| CPU (x64) | Intel Nehalem or AMD Bulldozer and newer |
| Additional on Intel Mac | AVX (Sandy Bridge and newer) |
| RAM | 8 GB comfortable, 4 GB is enough |
| Disk | ~200 MB |

On older processors (Core 2, Athlon II, Phenom II) OpenCode won't start —
this is a build limitation, not a configuration one.

---

## Check after installation

```bash
opencode --version
opencode debug paths
```

The second command shows where the config, database and logs are — useful if
you need help.

---

## Checklist

- [ ] I opened a terminal and know how to paste commands
- [ ] On Windows I know PowerShell from cmd (and that we skip WSL today)
- [ ] I know my platform and architecture
- [ ] OpenCode is installed and responds to `--version`
- [ ] I understand where to look for the problem if it won't start
