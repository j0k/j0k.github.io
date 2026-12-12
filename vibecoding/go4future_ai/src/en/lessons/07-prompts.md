# 07. Two ways: prompt and AGENTS.md

**15 minutes · the key lesson**

---

## Two ways to control the agent

| Way | When to use |
| --- | --- |
| **Prompt in the terminal** | a one-off task, an edit, a question |
| **AGENTS.md** | permanent project rules, recurring requirements |

A prompt is a conversation. `AGENTS.md` is an instruction that is read
automatically at the start of every session.

---

## Way 1: a prompt in the terminal

Start OpenCode in the project folder and just write the task:

```
Add a "Consultation" card to the services block with a two-line description
and the price "from 5000 ₽". Style — like the other cards.
```

That's how 80% of everyday edits are done. Fast, without extra files.

---

## Way 2: AGENTS.md

Create a file `AGENTS.md` in the project root:

```markdown
# Project: one-page site

## What this is
A one-page personal site. A single index.html file, styles inline.

## Rules
- Interface language: English.
- No external libraries, fonts or CDNs.
- Mobile layout is required: from 320px wide.
- No Lorem ipsum — real text only.

## Commands
- Check the site: open index.html in a browser
- Undo changes: git checkout -- .

## What not to do
- Do not create package.json, a build step or frameworks.
- Do not rename index.html.
```

Now the agent knows the rules **before** you repeat them. And it won't
suggest React where a single HTML file is needed.

---

## Why this matters more than prompts

A prompt works once. `AGENTS.md` — every session, automatically,
without your involvement.

Order of influence on the result:

```
context and statement  >  check  >  iterations  >  model  >  prompt words
```

`AGENTS.md` is exactly "context and statement". The strongest part.

---

## Rules for a good AGENTS.md

- **Short.** No more than 40 lines. The agent reads a long file worse.
- **Checkable.** "Write good code" is not a rule. "Mobile version
  from 320px" is a rule.
- **No history.** Not "we tried React and gave up", but "we don't use
  frameworks".

---

## Checklist

- [ ] I understand the difference between a prompt and `AGENTS.md`
- [ ] `AGENTS.md` is created in the project
- [ ] It has no more than 40 lines and all rules are checkable
- [ ] After creating the file the agent stopped suggesting extra technologies
