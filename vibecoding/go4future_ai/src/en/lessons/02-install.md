# 02. Installing OpenCode and Snaper

**20 minutes · everyone at their laptops**

---

## What we install

| Tool | Why |
| --- | --- |
| **OpenCode** | an agent in the terminal: reads files, edits, runs commands |
| **Snaper** | a fallback if OpenCode won't install (snaper.ru) |

If you already work in Claude Code, Cursor, Gemini CLI, Codex, Qoder or
GigaCode — **that's fine**. The principles are the same, the syntax differs.
Stay in your tool and carry over the course examples by meaning.

---

## Step 1. Check what's already installed

```bash
opencode --version
git --version
node --version
```

If `opencode` is not found — install it. `git` is required, `node` —
for one of the installation methods.

---

## Step 2. Install OpenCode

Choose **one** method for your system.

**macOS / Linux (curl):**

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

**macOS (Homebrew):**

```bash
brew install anomalyco/tap/opencode-v2
```

**Via npm (any system with Node):**

```bash
npm install -g @opencode/cli
```

> OpenCode for Windows via package managers is not supported —
> use WSL or the standalone binary (see lesson 03).

---

## Step 3. Connect a model

Start OpenCode in any folder:

```bash
opencode
```

Inside, enter:

```
/connect
```

and choose a provider — OpenCode Console, Anthropic, OpenAI, Google or your own.
The key is pasted once and then stored in the config.

---

## Step 4. First run

```bash
mkdir -p ~/edu/sandbox && cd ~/edu/sandbox
opencode
```

Ask something simple:

```
What project is in this folder? What files are there and what do they do?
```

**Acceptance:** the agent listed the files that actually exist and didn't invent extra ones.

---

## If something went wrong

| Symptom | What to do |
| --- | --- |
| `command not found: opencode` | restart the terminal, check `PATH` |
| installation fails on CPU | you need a processor newer than 2010, see lesson 03 |
| the model won't connect | check the key, try another provider |
| nothing helps | Snaper, lesson 04 |

---

## Checklist

- [ ] `opencode --version` prints the version
- [ ] `/connect` succeeds, a model is selected
- [ ] The agent answered about the files in `~/edu/sandbox` without making things up
