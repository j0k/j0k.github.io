# 15. Bonus: a Telegram bot

**A separate task · materials and prompts**

---

> This lesson is not part of the two-hour master class. It contains a starting point:
> what you need to make a bot, and prompts to start with. We won't do it
> in full during the lesson.

---

## What the bot does

Three functions that give the feeling "this works":

1. **Talks like you** — answers questions about you, your expertise, services.
2. **Books meetings** — shows free slots and records the choice.
3. **Passes it to the owner** — if a question is outside its area, sends
   you a notification.

---

## What you'll need

| What | Why |
| --- | --- |
| Telegram account | for the bot |
| `@BotFather` | create the bot and get a token |
| Model key | the same as for OpenCode |
| Project folder | `~/projects/my-bot` |

---

## Prompt: the bot skeleton

```
Create a Telegram bot project in Python in the folder ~/projects/my-bot.
Library: python-telegram-bot. Read the token from the .env file.
Functions:
1) answers questions using my profile from profile.md;
2) offers three free slots for a meeting and records the choice in bookings.json;
3) if it can't answer — forwards the question to the owner in chat and tells
   the user it has been passed on.
Structure: bot.py, profile.md, .env.example, README.md with launch steps.
Don't add a database or webhooks — polling only.
```

---

## Prompt: a profile, "like me"

```
Fill in profile.md based on this text about me: <paste the text>.
Sections: who I am, how I help, whom, frequent questions and answers, what I don't do.
Write in the first person, in short phrases. Only facts from the text.
```

---

## Prompt: meeting booking

```
Add meeting booking to the bot. Store slots in slots.json
(date, time, busy/free). Show only free ones.
After a choice — write it to bookings.json and confirm to the user.
If there are no free slots — suggest writing to the owner.
```

---

## What's important to understand

- A bot is the same cycle: step, check, commit.
- Secrets (tokens) are **never** committed: add `.env` to `.gitignore`.
- The bot runs locally; for constant operation you need a server — that's
  the next stage.

---

## Checklist

- [ ] I understand the bot's three functions
- [ ] I know where to get the token (`@BotFather`)
- [ ] I understand why `.env` doesn't end up in git
