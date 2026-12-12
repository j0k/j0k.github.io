# 06. Git: commits and rollbacks

**15 minutes · insurance at every step**

---

## Why you need this right now

The agent changes files quickly. Sometimes not what you asked for. Without a history
of changes, the only way to fix it is to redo everything from scratch.

Git gives you a "back" button. Set it up once — insurance for the whole project.

---

## Step 1. Initialization

```bash
cd ~/edu/my-site
git init
git add .
git commit -m "first commit: empty scaffold"
```

From this moment, every meaningful change is a separate commit.

{{shot:git}}

---

## Step 2. A ritual for every step

```
asked the agent → looked at the result in the browser → happy?
yes → git add . && git commit -m "what I did"
no  → git checkout -- .
```

{{fig:git-cycle}}

The last command rolls back **uncommitted** changes. It's your main
tool when the agent "improved" the wrong thing.

{{shot:rollback}}

---

## Step 3. What to write in the commit message

Bad: `update`, `fix`, `changes`.
Good: what changed and why.

```
added the contacts block and links to telegram
```

In a week you'll thank yourself.

---

## Useful commands

```bash
git status                 # what changed
git diff                   # what exactly changed
git log --oneline          # history
git checkout -- .          # roll back uncommitted changes
git reset --hard HEAD      # roll everything back to the last commit
```

`git reset --hard` is heavy artillery: it deletes even what you didn't commit.
Use it deliberately.

---

## What we do NOT do today

We don't set up GitHub, don't push to the cloud, don't work with branches.
That's the next step, after the workshop. Today a local history is enough.

---

## Checklist

- [ ] `git init` is done in the project folder
- [ ] There is at least one commit
- [ ] I checked the rollback: changed a file, ran `git checkout -- .`, the change went away
- [ ] I understand the difference between `checkout -- .` and `reset --hard`
