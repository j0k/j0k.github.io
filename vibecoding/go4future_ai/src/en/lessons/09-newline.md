# 09. Ctrl-J: line break

**5 minutes · practice at every laptop**

---

## The problem

You're writing a multi-line task to the agent. You press `Enter` — the message
gets sent in the middle of a thought. Annoying, right?

In the input field:

- `Enter` — **sends** the message;
- a line break — a **different** key.

---

## The solution

| Key | Works |
| --- | --- |
| **`Ctrl+J`** | almost always, in any terminal |
| `Shift+Enter` | only if the terminal passes Shift through |
| `Ctrl+Enter` | depends on the terminal |
| `Option+Enter` | on macOS, if "Option as Meta" is enabled |

**Put your money on `Ctrl+J`.** It doesn't let you down.

---

## Why Shift+Enter lets you down

The classic `Terminal.app` on macOS doesn't support the extended keyboard
protocol. For it, `Shift+Enter` is the same as a regular `Enter`.
The application receives "send" and honestly sends.

This is a terminal limitation, not an OpenCode one. `Ctrl+J` is passed as a separate
control character — that's why it works everywhere.

---

## Let's check right now

1. Open OpenCode in the project folder.
2. Write the first line of the task.
3. Press `Ctrl+J`.
4. Write the second line.
5. Make sure the cursor moved to a new line and the message wasn't sent.

**Acceptance:** there are two lines in the input field, the message wasn't sent.

{{shot:ctrlj}}

---

## If you want Shift+Enter

You can set it up, but it's not required:

- **iTerm2 / Ghostty / Kitty / WezTerm** — Shift+Enter works out of the box;
- **Terminal.app** — enable "Use Option as Meta key" and use
  `Option+Enter`.

---

## Checklist

- [ ] I know that `Enter` sends and `Ctrl+J` breaks the line
- [ ] I checked `Ctrl+J` in my OpenCode
- [ ] I understand why `Shift+Enter` doesn't work everywhere
