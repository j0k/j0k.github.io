# 03. Installation on any platform

**10 minutes · a reference, not a lecture**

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

- [ ] I know my platform and architecture
- [ ] OpenCode is installed and responds to `--version`
- [ ] I understand where to look for the problem if it won't start
