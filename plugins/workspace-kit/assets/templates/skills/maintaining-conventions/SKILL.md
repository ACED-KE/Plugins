<!--
  workspace-kit template — maintaining-conventions
  This file is STAMPED into the user's workspace at .claude/skills/maintaining-conventions/SKILL.md
  by the /workspace-kit:setup installer, then tailored to the user. Strip this comment before injection.
-->
---
name: maintaining-conventions
description: Use when something about how you work changes and the workspace's memory should change with it — a milestone shipped, a tool or convention was adopted/changed/reversed, you learned something a future cold Claude will need, or you just restructured a part of the workspace. Keeps each area's CLAUDE.md and notes current so the system stays accurate and self-improving.
---

# Maintaining Conventions

This is the skill that keeps your workspace **honest over time.**

Your CLAUDE.md files are Claude's memory — it reads them automatically and treats them as true. So the moment reality drifts from what they say, Claude starts acting on stale facts: pointing at a tool you dropped, following a process you changed, missing something you just learned. This skill is the fix. When something changes, you update the memory to match — and the system stays current on its own instead of slowly going wrong.

Think of it as the partner to `tracking-work`. That skill keeps the **task** current (what you're doing right now). This one keeps the **scope's standing context** current (what's true about this area in general). Same instinct, different surface.

## When this fires

Reach for this whenever something durable changes — not for every tiny edit, but whenever a future-you (or a fresh Claude with no memory of today) would otherwise be working from a wrong picture:

- **A milestone shipped** — a project moved forward, a thing got finished, where things stand is now different.
- **A tool or convention changed** — you adopted something new, swapped one way of doing things for another, or **reversed** a decision (reversals are the easiest to forget to write down and the most expensive to leave stale).
- **You learned something a cold agent would need** — a fact about how this area works, a gotcha that bit you, a rule worth following next time.
- **You just restructured a scope** — renamed folders, split an area, moved things around. The map in CLAUDE.md no longer matches the territory.

A good habit: at the end of a session where you changed how a part of the workspace works, do a quick sweep — "does any CLAUDE.md now say something that isn't true anymore?"

## How to do it

### 1. Read before you write — never edit blind

Open the CLAUDE.md (or notes file) you're about to change and read it first. You're editing a living document, not writing a new one. You need to know what it currently claims before you can tell what's now wrong.

### 2. Rewrite the "where things stand now" section in place

Every area's CLAUDE.md has a **current state** section — what's true right now. When that changes, **rewrite it so it reads as true today** — don't stack a new "Update:" block on top of the old one. It's the same single-snapshot discipline as `tracking-work`'s live state: the old version gets **demoted down into the timeline** notes file (the only place you append), not crossed out at the top. If you catch yourself writing "Update 2:" near the top of a CLAUDE.md, stop — fix the snapshot instead.

### 3. Route each thing to where it belongs

Not everything goes in CLAUDE.md. CLAUDE.md is loaded into *every* session, so every line there is a permanent tax — keep it lean and signal-dense. Push depth down into notes files that only get read when needed. Use this routing:

| What you've got | Where it goes |
|---|---|
| A rule Claude should follow, or a "look here" pointer | **CLAUDE.md** (the always-loaded layer — keep it short) |
| The deeper *why* behind a choice | `resources/memory/decisions.md` |
| A costly mistake or trap to avoid | The worst one inline in CLAUDE.md; the rest overflow to `resources/memory/gotchas.md` |
| What was tried, what shipped, what got shelved | `resources/memory/timeline.md` |

The notes files (`decisions.md`, `gotchas.md`, `timeline.md`) are **append-only** — you add to them, you don't rewrite them. They're the long memory; CLAUDE.md is the short, current one.

**These files are created on first use, not up front.** Setup leaves `resources/memory/` empty on purpose — these depth files only appear the first time you actually have something for one. So the first time you route a decision, gotcha, or milestone here, **create the file** (and the `resources/memory/` folder if it's not there yet), then add your entry. That's expected, not a sign anything's wrong.

### 4. Action the ripples — a change rarely touches one file

This is the part people skip, and it's where staleness actually creeps in. When you change one thing, **other files may now point at a ghost.**

If you retired a tool, every CLAUDE.md or note that names that tool is now wrong. If you renamed an area, every pointer to the old name is broken. **Don't just fix the one file in front of you — find the others and fix them too.** Treat a ripple as concrete work, not an observation: "because I dropped tool X, I now have to update the two files that mention it," then go update them. A note you make but don't act on is a half-finished job.

A quick way to find ripples: search the workspace for the old name or the changed term, and check each hit.

### 5. Leave the human-authored parts alone

Some sections are written by the person, not by Claude — a Vision, a statement of intent, a "what I'm trying to build here." These are often marked (e.g. a `Vision` heading or a comment saying human-authored). **Don't rewrite those.** Update the state and the facts around them; leave the person's own words untouched unless they ask.

### 6. Evidence before assertion

Don't write down a state you can't point to. If you're about to claim something is true — a tool is live, a project is done, a process works — make sure you actually checked, not just assumed. CLAUDE.md is treated as fact by every future session, so a confident wrong line there does real damage. If you're not sure, say you're not sure, or go confirm it first.

## Why this is a skill, not an automatic rule

This isn't wired to run on its own, by design: **durable knowledge in plain words, in the right place, is what lasts** — not machinery that tries to enforce it. A mechanism can't tell a meaningful change from a typo, or judge *where* a piece of knowledge belongs; you can, so this stays a judgment call you (and Claude) reach for. The nightly `tidying-workspace` skill runs a lighter version of this sweep on a schedule to catch what got missed in the moment — this is the in-the-moment version, that's the safety net.

## The test

After you've updated things, ask: **if a fresh Claude opened this area tomorrow with no memory of today, would it have the right picture?** Right current state, no dead pointers, the new fact captured where it'll be found, the human's own words intact. If yes, the memory is current and the system just improved itself. That's the whole job.
