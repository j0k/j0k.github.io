# 11. Tables and prompts for them

**10 minutes · structure instead of a wall of text**

---

## Why tables

The agent likes to produce long text. It's inconvenient to read, and
impossible to compare. A table solves both tasks: the structure is visible and it's easy to compare.

Tables are useful when you need to:

- compare options (models, prices, approaches);
- show a plan step by step;
- put requirements into a checklist;
- break down services or pricing plans.

{{shot:table}}

---

## Prompt: comparing options

```
Compare in a table three ways to make a site:
static HTML, a Python generator, a ready-made builder.
Columns: way, launch speed, maintenance complexity, when to choose it.
No more than 4 rows and 4 columns. Without intros or conclusions.
```

---

## Prompt: a work plan

```
Make a plan table: step, what we do, result, how we check it.
Five steps, each no longer than 15 minutes. No explanations after the table.
```

---

## Prompt: services and prices

```
Make a services table: name, what's included, timeframe, price.
Three services. Leave the price as a placeholder "___ ₽", I'll fill it in myself.
```

---

## Why this works

You define the **columns** in advance. The agent can't "spread its thought" — the structure
limits the shape of the answer.

Rule: **if you'll have to compare the answer — ask for a table right away.**

---

## How a table ends up in markdown

In markdown a table is written like this:

```markdown
| Approach | Speed | When to choose |
| --- | --- | --- |
| HTML | immediately | one-page site, landing |
| Generator | one evening | many pages |
```

The agent will generate it itself if you write "make a table".

---

## Checklist

- [ ] I understand when a table is better than text
- [ ] I can set the columns in a prompt
- [ ] I got at least one table from the agent and put it into the project
- [ ] I checked the table in the browser: sorting and filtering work
