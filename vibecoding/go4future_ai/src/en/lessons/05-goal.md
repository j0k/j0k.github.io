# 05. Goal: a business-card site

**5 minutes · setting the task**

---

## Why a site specifically

The first project should be:

- **visible** — it opens in the browser, the result is obvious;
- **simple** — one page, no database and no authorization;
- **useful** — you can actually use it, not just show it in a chat;
- **safe** — if it breaks, nothing is lost.

A business-card site covers all four points. It's the ideal first project.

---

## What the business card should have

The minimum set that makes the page meaningful:

| Block | Why |
| --- | --- |
| Name and what you do | a person understands who you are in 3 seconds |
| Services or topics | what you can be ordered to do or asked about |
| Contacts | how to get in touch |
| Experience or cases | why you can be trusted |

That's it. Nothing more is needed in the first topic. Beauty — later, structure first.

---

## Formulating the task for the agent

Bad:

```
Make me a beautiful site
```

Good:

```
Create a one-page business-card site in the folder ~/edu/my-site.
One file index.html, styles inside, no external libraries.
Blocks: name and profession, 3 services, contacts, a short "about me" block.
Russian language, calm minimalist style, system font.
```

The difference is in checkability. The second request can be accepted or rejected
by concrete signs; the first — only "like / don't like".

{{shot:build}}

---

## Readiness criterion

The site is ready if:

- [ ] The file `index.html` exists in the project folder
- [ ] It opens with a double click in the browser
- [ ] All four blocks are visible
- [ ] There are no external links to libraries and fonts
- [ ] The text is in Russian and without placeholders like "Lorem ipsum"

---

## Checklist

- [ ] I understand why the first project is a site, not an app
- [ ] I know the four mandatory blocks
- [ ] I can reformulate "make it beautiful" into a checkable task
