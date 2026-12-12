# 08. One folder — one project

**5 minutes · a rule that saves weeks**

---

## The rule

```
~/edu/my-site/        ← business-card site
~/edu/landing/        ← project landing page
~/edu/telegram-bot/   ← bot
```

Every project — its own folder. Always. No exceptions.

---

## Why this isn't a formality

The agent reads files from the current folder. If two projects are in it, it sees
both and starts to **mix contexts**:

- edits from one project end up in the other;
- `AGENTS.md` of one project applies to the other;
- `git` at the root doesn't understand what to commit;
- "why did it break" becomes an unsolvable question.

This is not a hypothetical problem. It's the most common reason why
people's "agent gets dumber".

{{fig:folders-graph}}

---

## What the disaster looks like

```
~/Documents/
├── index.html          ← whose site is this?
├── index-2.html
├── final.html
├── AGENTS.md           ← for which project?
├── bot.py
└── old-site/
```

In such a folder you can neither roll back nor understand what's happening. The agent will
confidently get confused, and you will blame the model.

---

## How to do it right

```bash
mkdir -p ~/edu/my-site
cd ~/edu/my-site
git init
```

One folder. One `AGENTS.md`. One git repository. One task.

---

## How to move if it's already mixed

1. Create a new clean folder for a specific project.
2. Move only the files of this project there.
3. `git init` in the new folder.
4. Put a file `MOVED.md` in the old folder with a link to the new place —
   so you don't have to search in a month.
5. Don't delete the old folder for two weeks.

---

## Checklist

- [ ] Each of my projects has its own folder
- [ ] The project folder has one `AGENTS.md` and one git repository
- [ ] I understand why mixing projects breaks the agent
