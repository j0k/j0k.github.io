# 13. Adding elements and running

**25 minutes · the main practice**

---

## The work cycle

```
asked → looked at the files → opened in the browser → liked it?
  yes → commit
  no  → rollback or refinement
```

This cycle repeats as many times as needed. No magic.

---

## Step 1. Open the site locally

The simplest way: double-click `index.html`. The browser will open the file
from disk.

If you want it "like a real server":

```bash
cd ~/edu/my-site
python3 -m http.server 8000
```

and open `http://localhost:8000`. To stop — `Ctrl+C`.

---

## Step 2. Add a block

Prompt:

```
Add a "How I work" block after the services block: three steps with short
descriptions. Style — like the other blocks, no new colors.
```

Then:

1. Look at `git diff` — what changed.
2. Open it in the browser — how it looks.
3. You like it — commit. You don't — `git checkout -- .`.

---

## Step 3. Check on a phone

Shrink the browser window to a narrow width. If the text falls apart — that's a bug,
not "fine on a big screen".

Prompt for fixing it:

```
At a width of 320px the services block breaks: the cards overlap each other.
Make them go in a single column. Don't change the desktop version.
```

---

## Step 4. Final commit

```bash
git add .
git commit -m "added the «How I work» block, mobile version checked"
```

---

## What counts as a finished result

- [ ] The site opens without errors
- [ ] All blocks are visible and readable
- [ ] Nothing falls apart on a narrow screen
- [ ] The git history has meaningful commits
- [ ] You can roll back the last step with one command

---

## Checklist

- [ ] I launched the site locally (by double-click or via a server)
- [ ] I added at least one block through the agent
- [ ] I checked the mobile width
- [ ] I made a commit after checking
