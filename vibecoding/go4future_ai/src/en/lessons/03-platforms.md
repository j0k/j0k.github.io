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

This is where three different windows get mixed up — and it is the main reason
installation "does not work":

| Window | What it looks like | What it is for |
| --- | --- | --- |
| **Windows Terminal** | modern, with tabs | recommended: opens both PowerShell and Ubuntu |
| **PowerShell** | blue background, prompt `PS C:\>` | this is where `wsl --install` runs |
| **cmd** | black window, `C:\>` | not suitable: the commands from this workshop do not work there |

How to open it:

1. Right-click the Start button → **Terminal** (Windows 11) or
   **Windows PowerShell (Administrator)**.
2. Or press `Win + X` — same list.
3. No Windows Terminal? Microsoft Store → "Windows Terminal", free, one click.

Two steps people skip most often:

- `wsl --install` must run **as administrator**, otherwise it refuses.
- After the reboot **Ubuntu** appears in the Start menu. Open that, not
  PowerShell: we install OpenCode with the Linux command, and in Ubuntu it works
  as is. The first launch asks you to pick a username and password — the
  password is not shown while you type, that is normal, just type and press Enter.

**Linux**

`Ctrl + Alt + T` in most distributions, or "Terminal" in the menu.

**How to paste commands**

`Ctrl + V` does not work in a terminal — it types `^V`. Paste like this:

| System | Paste |
| --- | --- |
| macOS | `⌘ + V` |
| Windows Terminal, Ubuntu | right-click with the mouse or `Ctrl + Shift + V` |

To check you are in the right window, type `echo $SHELL` — the answer looks like
`/bin/zsh` or `/bin/bash`. In PowerShell the same command prints nothing: if you
meant to work in Ubuntu, that is the wrong window.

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

Windows package managers are not supported for OpenCode. Two working paths:

**Path 1 — WSL (recommended):**

```powershell
wsl --install
```

Restart, open Ubuntu and run the installation as on Linux:

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

**Path 2 — standalone binary:**

1. Download `opencode-windows-x64.zip` from the download page.
2. Unpack it into `C:\tools\opencode`.
3. Add this folder to `PATH` (Settings → Environment Variables).
4. Open PowerShell and check: `opencode --version`.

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
- [ ] I know my platform and architecture
- [ ] OpenCode is installed and responds to `--version`
- [ ] I understand where to look for the problem if it won't start
