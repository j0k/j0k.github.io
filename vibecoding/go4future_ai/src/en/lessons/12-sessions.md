# 12. Ctrl+P, session-id, continuation

**10 minutes · how to get back to work**

---

## `Ctrl+P` — everything in one place

`Ctrl+P` opens the list of commands and sessions. From there you can:

- go to another session;
- find a command you forgot;
- look at the settings.

This is your OpenCode "map" if something got lost.

{{shot:sessions}}

---

## What a session is

A session is one working context. A new task — a new session.

A good habit: **one task — one session.** Mixing "making a site"
and "fixing the bot" in one session is a direct path to confusion.

---

## session-id: how to find your session

Every session has an identifier. It's needed to:

- return to it later;
- ask for help by naming a specific session;
- hand the work over to another person.

You can find it via `Ctrl+P` (the session list) or with the command:

```bash
opencode debug paths
```

and the path to the session database will tell you where they are stored.

---

## How to continue a past session

1. `Ctrl+P`.
2. Choose a session from the list.
3. Continue from where you stopped: the context is preserved.

If the session has become too long and the agent "drifted" — don't heroically
continue, but **start a new one** and move the important things into `AGENTS.md`.

---

## When to start a new session

Signs it's time:

- the agent repeats the same mistake;
- you no longer remember what was said ten messages ago;
- the task has changed ("now let's talk about the bot").

Rule: **a new goal — a new session.**

---

## Checklist

- [ ] I can open `Ctrl+P` and find a session
- [ ] I know where to get the session-id
- [ ] I understand when to continue a session and when to start a new one
