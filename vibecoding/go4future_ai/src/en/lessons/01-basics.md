# 01. Basics: models, context, memory

**20 minutes · theory with examples**

---

## 1. What a language model actually is

A model is a function that predicts the next token from text:

```
next_token(context) → probability distribution
```

Everything else is a consequence. It doesn't "think", doesn't "remember you", doesn't "know your
business". It continues the text the way similar texts did in the training
data.

This is not disparagement. It's an explanation of **why it makes mistakes so confidently**:
a plausible continuation and a correct fact are different things.

---

## 2. Context is working memory, not a warehouse

Every request is assembled anew from:

```
system policy → project instructions → open files → history → your question
```

All of it is a budget. The more junk in the context, the less is left
for what matters.

**Mental model:** the agent doesn't have "project memory", it has a desk onto which you
lay out papers every time. What you didn't put down isn't there.

---

## 3. What the model remembers between sessions

Short answer: **nothing, unless you put it into files.**

| What | Where it lives | Survives a restart? |
| --- | --- | --- |
| History of the current session | in the session | while the session is open |
| Your rules | `AGENTS.md` in the project | yes |
| Project code and structure | files on disk | yes |
| "I told you yesterday" | nowhere | no |

Hence the main practical conclusion: **project memory is files, not conversation.**
Everything that must survive a restart is written into `AGENTS.md` and into the code.

---

## 4. What an agent is and how it differs from a chat

A chat answers with text. An agent **acts**: reads files, edits them, runs
commands, asks for permission.

| Ordinary chat | Agent |
| --- | --- |
| produces text you copy | creates files itself |
| doesn't see your project | reads your project |
| is wrong in text | is wrong in files |
| nothing to check with | you can run it and look |

This is exactly why vibe coding works at all: the result can be **run**
and seen, not just read.

---

## 5. Order of influence on the result

```
context and statement  >  presence of a check  >  iterativeness  >  model  >  prompt words
```

In translation: a correct `AGENTS.md` and a working check give more than a change of
model. And "magic words" like "think step by step" give the least.

---

## Understanding checklist

- [ ] I can explain in my own words why the model is confidently wrong
- [ ] I understand that context is a budget, not infinite memory
- [ ] I know where "project memory" lives and why it is files
- [ ] I can tell a chat from an agent by three signs
