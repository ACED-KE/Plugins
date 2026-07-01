<!--
  workspace-kit stamped template — tracking-work skill.
  This file is copied into the user's .claude/skills/tracking-work/SKILL.md by /workspace-kit:setup,
  then lightly tailored to how THIS user tracks work (the Status vocabulary, the "how we track" phrasing).
  It is written as a finished, working skill: stamped untouched, it already works — tailoring only sharpens it.

  TAILOR ONLY these two surfaces:
    1. The Status values — the words after "Status:" in the two YAML blocks below AND the matching
       inline comment "# To Do | Doing | Waiting | Done". Swap them to the user's own words consistently
       in BOTH places (the frontmatter value and the comment), so the stamped file reads internally consistent.
    2. The plain-English "how we track" sentences in the body.

  FROZEN — copy verbatim, do NOT reword, compress, or localize:
    - The entire `description:` line. That enumerated list is the trigger; shrinking it is how the skill
      stops firing without the user reminding the agent. No Status/tracking word belongs in it.
    - The `<project-or-area>/tasks/<task-name>/` and `1-projects/` / `2-areas/` path strings — UNLESS Step 3
      of setup adapted the top-level bucket names away from PARA, in which case match them to what was
      actually created.

  Strip this comment block before stamping into the user's workspace.
-->
---
name: tracking-work
description: Use when working on any non-trivial task — a multi-step build, a multi-iteration design or brainstorm session, a change spanning multiple files, setting up a new project or area, a migration or restructure, or any work that produces a durable artifact someone will reuse later. Keeps the work in one plain-markdown file that you (or a fresh Claude, days later, with no memory of this) can pick up cold and instantly know the current state, the decisions made, and the next step.
---

# Tracking Work

A lightweight task.md lifecycle. Any non-trivial piece of work gets **one plain-markdown file** that you keep current as you go — so picking it up cold, after the chat resets or days later, takes a single read. No special tools, no app, just a markdown file in the right folder.

Why this matters: Claude has no memory between sessions. When a chat ends, everything in it is gone. The task.md file *is* the memory for a piece of work — it's how tomorrow's session (or you, after a week away) knows exactly where things stand without you having to re-explain it all.

## The anchor file

One file per task: **`<Task Name> - task.md`**, living in **`<project-or-area>/tasks/<task-name>/`**. (PARA folders: `1-projects/`, `2-areas/`. The task gets its own folder so everything it produces — notes, drafts, data — lives together, indexed by the task.md.)

The file has two halves with opposite rules:

- **Live state (top)** — what is true *right now*. A single current snapshot, rewritten in place as things change.
- **Session log (bottom)** — what happened, newest first. Append-only — you add to it, never edit what's already there.

A small block of settings sits at the very top (this is just plain text Claude reads):

```yaml
---
Status: Doing    # To Do | Doing | Waiting | Done
Project: <project or area this belongs to>
---
```

## Live state — the sections

These describe the *now*. Keep them current; cut anything that no longer applies.

- **Objective** — the one-line outcome. What does finishing this look like?
- **Intent** — what it's *for*, what "done" / good looks like, and what's explicitly *not* in scope. This is the part a cold reader needs most — it's the difference between picking up the work and guessing at it.
- **Decisions** — choices made, each with its *why*. The why is what stops a future reader (or you) from re-arguing or quietly undoing a settled call.
- **Working / Open** — what's confirmed good, and what's still broken or unresolved. Write down dead ends as plainly as wins — a known "this didn't work" saves the next person from walking the same wall.
- **Open Questions** — unknowns and forks not yet decided.
- **Next Steps** — a checkbox list, `- [ ]`, in order. The literal to-do list — the first thing anyone reads to know what to do next.

## The one discipline that matters

**Live state is a single current snapshot — rewrite it in place. Never stack dated "Update" blocks on top of it.**

When something changes, *edit the section* so it reads as true right now. The old version doesn't get crossed out at the top or buried under a fresh header — it gets **moved down into the session log**, which is the only part of the file you append to. A cold reader has to see what's true *now* in the first screenful, not reconstruct it by reading five stacked updates bottom-to-top.

If you catch yourself about to write "UPDATE 2:" near the top — stop. That belongs in a dated block at the bottom. Fix the snapshot above instead.

(This same idea — *rewrite the "now" in place, push the old version down* — is how the whole workspace stays current. The conventions skill keeps an area's CLAUDE.md fresh the same way, and the nightly tidy does it across everything. Learn it once here.)

## Session log — the bottom

Each work session, **add a dated block to the top of the log** (so newest is always first):

```markdown
## 2025-01-15
**Goal:** what this session was trying to do.
**Did:** the steps taken and what actually happened — outcomes, not just intentions.
**State:** where things stand at the end of this session.
**Resume:** one line — the exact next thing to pick up. (write this whenever you stop mid-stream)
```

The `Resume:` line is the handoff. If work stops halfway, that single pointer is what lets the next session start without re-deriving everything from scratch.

## When to start

Start tracking **early** — the moment the work is clearly non-trivial: any multi-step build, anything that'll span more than one sitting, or anything producing something someone will reuse. Set up the task folder and file *before* the work piles up untracked. Reconstructing the state after the fact is lossy, and if the chat resets before anything's written down, it's just gone.

Not every conversation is a task — a quick question isn't. But the moment one clearly *is* a real piece of work, give it its anchor.

## The quality bar — the whole test

Would someone picking this up cold know **what was being done, what happened, and what's next** — without having to ask? That's it. Every line should orient. Decisions carry their why. Dead ends are written down as plainly as wins. If the file passes that one read, it's doing its job.

## Template

Copy this to start a new task.md:

```markdown
---
Status: Doing
Project: <project or area this belongs to>
---

# <Task Name>

## Objective
<one-line outcome — what finishing looks like>

## Intent
<what it's for · what done/good looks like · what's out of scope>

## Decisions
- <decision> — <why>

## Working / Open
- Working: <what's confirmed good>
- Open: <what's broken or still unresolved>

## Open Questions
- <unknown or fork not yet decided>

## Next Steps
- [ ] <next action>
- [ ] <next action>

---

## 2025-01-15
**Goal:** <what this session aimed at>
**Did:** <steps + what actually happened>
**State:** <where it stands now>
**Resume:** <the exact next thing to pick up>
```
