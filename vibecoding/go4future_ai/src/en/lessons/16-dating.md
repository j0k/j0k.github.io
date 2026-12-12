# 16. Bonus: a dating app

**A separate task · materials and prompts**

---

> Like lesson 15, this is not part of the two-hour master class.
> It's a starting point: what you need for a dating app and where to begin.

---

## Why this is a good learning example

A dating app seems complex, but it breaks down into understandable parts:

| Part | What it does |
| --- | --- |
| Profiles | profile, photo, interests |
| Search | filters by interests and city |
| Matches | mutual attraction |
| Messaging | messages between matches |

Each part is a separate small step. That's exactly how vibe coding works:
the big is broken into checkable pieces.

---

## Prompt: the profiles skeleton

```
Create a project in the folder ~/projects/dating.
Stack: Python + Flask, SQLite, Jinja templates, styles in one file.
Pages: profile list, profile card, profile creation form.
Profile fields: name, age, city, interests (list), about me.
Style: minimalist, mobile.
No registration or authorization at the first step.
```

---

## Prompt: matches

```
Add a "Like" button on the profile card.
Store likes in the likes table (who, whom).
If the like is mutual — show a "Match" badge in the profile list.
Don't add messaging at this step.
```

---

## Prompt: messaging

```
Add simple messaging for matches: a list of messages and an input field.
Store messages in the messages table (from, to, text, created_at).
No real time — refresh by button.
```

---

## What this teaches

1. **Decomposition.** A big idea breaks into steps of 15 minutes.
2. **Checking at every step.** The profiles work — move on to matches.
3. **Boundaries.** "No authorization at the first step" is also a rule,
   and it saves you a week of extra work.

The same approach as with the business-card site, only with more parts.

---

## Checklist

- [ ] I understand which four parts the app consists of
- [ ] I can break a big idea into checkable steps
- [ ] I understand why to give up authorization at the first step
