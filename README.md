<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/aced-light.png">
    <img src="assets/aced-dark.png" width="116" alt="ACED">
  </picture>
</p>

<h1 align="center">ACED Plugins</h1>

<p align="center">Plugins from ACED for Claude. Add the marketplace once, then install what you need.</p>

```
/plugin marketplace add aced-ke/plugins
```

---

## Workspace Kit

**Set up Claude to know your work.** One command builds the memory that makes Claude remember you, your folders, and the skills that keep it running. Made for people who don't write code.

You answer a few questions in plain language. Claude builds the rest:

- **A memory that knows you** — notes Claude reads on its own, every time it opens a folder, so you stop re-introducing yourself.
- **Your folders, your way** — shaped around how you already think about your work.
- **Nothing gets lost** — every task keeps its own running note, so you can pick anything back up cold.
- **It tidies itself** — each night it reviews what changed, updates your notes, and saves a record of your sessions.

You never touch a terminal setting. You answer; it builds.

### Install

Paste these into Claude, one after the other:

```
/plugin marketplace add aced-ke/plugins
/plugin install workspace-kit@aced
```

Then start the setup and answer in your own words:

```
/workspace-kit:setup
```

### What you end up with

A real workspace on your own machine — plain text files you own, that Claude reads and keeps current:

```
your-workspace/
  CLAUDE.md                 the notes that make Claude know you
  1-projects/  2-areas/  3-resources/  4-archive/
    clients/  content/  ops/       an area per part of your world, each with its own notes
  .claude/skills/           abilities that run themselves
    tracking-work  ·  tidying-workspace  ·  maintaining-conventions
  ai-workflow-center/       the plain-English manual for your own setup
```

It sets up how Claude thinks about your work. It doesn't reach into your email or your calendar, and nothing leaves your machine.

---

## What's here

| Plugin | What it does |
| --- | --- |
| **workspace-kit** | Sets up a whole Claude workspace from one guided command. |

More ACED plugins will land here over time. Add the marketplace once and you'll have them all in one place.

## License

[MIT](LICENSE) · built by [ACED](https://aced.ke)
