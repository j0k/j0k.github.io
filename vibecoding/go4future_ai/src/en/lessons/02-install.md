# 02. Installing OpenCode and Snaper

**20 minutes · everyone at their laptops**

---

## What we install

| Tool | Why |
| --- | --- |
| **OpenCode** | an agent in the terminal: reads files, edits, runs commands |
| **Snaper** | a fallback if OpenCode won't install — and a way to install it for you (snaper.ru) |

If you already work in Claude Code, Cursor, Gemini CLI, Codex, Qoder or
GigaCode — **that's fine**. The principles are the same, the syntax differs.
Stay in your tool and carry over the course examples by meaning.

{{fig:install-flow}}

---

## Step 1. Check what's already installed

```bash
opencode --version
git --version
node --version
```

If `opencode` is not found — install it. `git` is required, `node` —
for one of the installation methods.

{{shot:versions}}

---

## Step 2. Install OpenCode

Choose **one** method for your system. The command line is a perfectly normal
route: one command and you are done.

**macOS / Linux (curl):**

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

**macOS (Homebrew):**

```bash
brew install anomalyco/tap/opencode-v2
```

**Via npm / bun / pnpm / yarn (any system with Node):**

```bash
npm install -g @opencode/cli
```

**Windows:** package managers are not supported — use the standalone binary,
see topic 03. In PowerShell the `curl` / `npm` commands also work if the tool
itself is installed.

> **Do not want commands — let an agent do it.** Snaper with full access runs
> the installation for you, and you see every step. The ready prompt is in
> topic 04.

---

## Step 3. Connect a model

A model is not "the more expensive the better". At the workshop we take
**DeepSeek V4.1 Flash**: fast, cheap (about 22 ₽ per million input tokens), 1M
context, supports tool calling. For a one-page site it is more than enough.

Key and balance — one of two ways. Both work, pick either.

### Way A. Through Snaper (the easiest)

Snaper already has models and a balance — no separate key needed.

1. Settings → Models → pick **DeepSeek V4.1 Flash** (in the list it may appear as
   `deepseek/deepseek-v4.1-flash`).
2. Work in the Snaper chat: project folder, task in words, result in the
   browser. Everything described below is done with the same words.
3. One catch: OpenCode is a separate program, the Snaper key does not fit it. If
   you want OpenCode specifically — way B.

### Way B. Your own key from RouterAI

[routerai.ru](https://routerai.ru) is a Russian gateway to models: one key for
all of them, payment in rubles by card, SBP or invoice, no VPN and no foreign
cards.

1. Sign up: [routerai.ru/users/sign_up](https://routerai.ru/users/sign_up).
2. Top up: [routerai.ru/settings/billing](https://routerai.ru/settings/billing).
   200–300 ₽ is enough for the workshop and the first experiments at home.
3. Create a key: [routerai.ru/settings/keys](https://routerai.ru/settings/keys) →
   "Create". Copy `sk-...` — it is shown once.
4. Connect it to OpenCode. Start in any folder:

```bash
opencode
```

and inside enter:

```
/connect
```

In the list, type `routerai`, choose RouterAI, paste the key and press Submit.
The key is stored in OpenCode, no need to write it into the config.

5. Pick the model: `/models` → **DeepSeek V4.1 Flash**.

{{shot:models}}

   Or set it as default in `~/.config/opencode/opencode.json`:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "model": "routerai/deepseek/deepseek-v4.1-flash"
}
```

> **If you are outside Russia.** The same key and the same OpenCode work with
> [openrouter.ai](https://openrouter.ai) — same model identifiers
> (`deepseek/deepseek-v4.1-flash`), payment by foreign card.

> **Even faster: the RouterAI installer.** One command installs OpenCode and
> connects it to RouterAI right away:
>
> ```bash
> curl -fsSL https://routerai.ru/agent-install/install.sh | sh
> ```
>
> Then a menu, choose `opencode`, paste the key. The installer writes the
> provider and picks the model itself. Useful if OpenCode is not installed yet.

### If the key is there but the model does not answer

`401 Unauthorized` — OpenCode did not find the key. Check where it takes it from:

```bash
opencode auth list
```

`RouterAI ... stored` means the key was saved via `/connect`.
`RouterAI ... ROUTERAI_API_KEY environment` means it comes from an environment
variable. After changing the variable, restart OpenCode.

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

{{shot:welcome}}

---

## If something went wrong

| Symptom | What to do |
| --- | --- |
| `command not found: opencode` | restart the terminal, check `PATH` |
| installation fails on CPU | you need a processor newer than 2010, see topic 03 |
| the model won't connect | `opencode auth list`, reissue the key at routerai.ru |
| `401 Unauthorized` | key not found: `/connect` or the `ROUTERAI_API_KEY` variable |
| nothing helps | Snaper with full access — it will install for you, topic 04 |

---

## Checklist

- [ ] `opencode --version` prints the version
- [ ] The model is connected: DeepSeek V4.1 Flash (Snaper or RouterAI)
- [ ] `/models` shows the selected model
- [ ] The agent answered about the files in `~/edu/sandbox` without making things up
