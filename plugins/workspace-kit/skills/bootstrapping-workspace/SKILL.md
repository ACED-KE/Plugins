---
name: bootstrapping-workspace
description: Use when setting up a new local workspace for someone, deciding where a file belongs, creating a project or area, or writing/restructuring a CLAUDE.md — the folder method (PARA) and the CLAUDE.md memory hierarchy that makes Claude "know" the person and their work.
---

# Bootstrapping Workspace

How to lay out a local workspace so Claude can actually *know* the person who works in it — plain markdown, no special apps, no database. Two ideas carry everything: **PARA** (where each file lives) and the **CLAUDE.md hierarchy** (how Claude gets oriented — at the whole-person level, then per area, then deeper). The throughline: everything has a home, and the context Claude needs sits right next to the work it's for.

This is the folder-and-memory method the installer leans on. (The *why* behind the memory model — why CLAUDE.md gives Claude memory at all — lives in the understanding-the-system skill; read that first if the model isn't clear yet, then come back here for the shape.)

## PARA — the folder model

Four top-level buckets, ordered by how actionable they are:

| Bucket | Holds | Lifecycle |
|--------|-------|-----------|
| `1-projects/` | Time-bound work with a defined outcome | Ends when the outcome ships |
| `2-areas/` | Ongoing responsibilities, no end date | Persists |
| `3-resources/` | Reference material | Persists |
| `4-archive/` | Retired / inactive projects and areas | Frozen |

The line that matters most: **a project ends, an area doesn't.** "Launch the new site" is a project; "marketing" is an area. When a project ships, its whole folder moves to `4-archive/`.

PARA is the **recommended default** — it's simple, it scales, and "where does this go?" almost always has one obvious answer. But it's a model, not a law. If the person genuinely works in a different shape (say, a few long-lived domains with no real "project" boundary, or a team organized by client), adapt the top level to fit how *they* actually think — keep the **principle** (everything has a home, reference sits near the work that uses it) even if the four names change. Ask how they work before you assume PARA fits; don't force it onto a workflow it fights.

## The folder tree

```
<workspace-root>/
├── CLAUDE.md                  # root router: who this is + workspace map (+ optional docs/ import)
├── docs/                      # optional behavioral note(s), authored separately
│   └── how-i-work.md          # optional: voice, preferences, how they like to work
├── 1-projects/                # time-bound work with a defined outcome
├── 2-areas/                   # ongoing responsibilities, no end date
│   └── <area-name>/
│       └── CLAUDE.md          # area-scoped context (loads when working in this area)
├── 3-resources/               # reference material
├── 4-archive/                 # retired / inactive
└── .claude/
    └── skills/                # the person's own skills, reachable everywhere
```

Inside any project or area:

```
<project-or-area>/
├── CLAUDE.md           # context for this scope (loads on demand when working here)
├── <Name>.md           # optional home page — overview, links, current status
├── tasks/
│   ├── <task-name>/
│   │   └── <Task Name> - task.md
│   └── completed/      # finished task folders move here
└── resources/          # reference specific to this project/area
```

## Placement rules

- **Each project/area is one home of context.** Its own work, its own task folders, its own reference, and its own `CLAUDE.md` all live together — context stays close to the work it's for.
- **Tasks live in `tasks/<task-name>/`** inside the project or area they belong to. Each task gets its own folder with one anchor file, `<Task Name> - task.md` (the tracking-work skill owns its shape). Check `tasks/` for related prior work before creating a new folder.
- **Artifacts live in the task folder** — notes, specs, scripts, generated data sit alongside the `task.md` that produced them, never scattered in the project root or some app's default path. The task folder is the single index of everything that task created.
- **`completed/`** holds finished task folders — move a task folder there when its work is done, so the active `tasks/` view stays clean.
- **`4-archive/`** is the top-level graveyard for *whole* retired projects or areas. `completed/` is per-project (finished tasks inside live work); `4-archive/` is for an entire project/area going inactive.
- **`3-resources/`** is for reference that isn't tied to one project. Reference that *is* tied to a project lives in that project's own `resources/`.

## The CLAUDE.md hierarchy — how Claude gets oriented

A `CLAUDE.md` is a plain-markdown notes file that Claude reads automatically whenever it opens the folder it sits in. That single behavior is what gives Claude memory — and stacking these files at the right levels is what makes Claude "know" the person and their work without anyone re-explaining it each session.

They **nest**, and each level loads when it's relevant:

1. **Root `CLAUDE.md`** — the **whole-person (or whole-org) context.** Always loaded, every session. Who this is, what they do, their domains/areas, how they like to work, the workspace map. This is the foundation; keep it lean.
2. **Area / project `CLAUDE.md`** — the **scope context.** Loaded on demand when Claude is working inside that area or project. What this area is, how things are done here, where things stand now, pointers to its depth notes. It can be a bit richer than the root, because it only loads when it's actually needed.
3. **Deeper subfolder `CLAUDE.md`** — **local specifics**, for a sub-area inside a larger one. Same on-demand logic, very short — just the details that scope needs that the parent doesn't carry.

When Claude opens a task three levels deep, it has the root (who you are) **plus** the area (how this domain works) **plus** the subfolder (this corner's specifics) — all stacked, no one pasting context. That layering *is* the memory.

### The one rule that keeps it working: signal density

Every line in a `CLAUDE.md` is a tax — the root one most of all, since it loads into *every* session. So the discipline is: **keep each level lean, and push detail down to where it's used.** Each line should either *act directly* (a rule Claude follows) or *point* ("look here for X"). A `CLAUDE.md` is not a table of contents of everything in the folder — it's a dense, scannable orientation. When something gets long, it belongs deeper down the tree (an area note, or a depth file in that area's `resources/`), not bloating a level above it.

### Skills are scoped the same way

Skills (repeatable abilities Claude can use) follow the same nesting logic as CLAUDE.md:

- A skill in the **root `.claude/skills/`** is reachable **everywhere** — those are the workspace-wide abilities (tracking work, keeping conventions current).
- A skill placed **inside an area** is only reachable when that area is open — a capability that lives where it's used.

Put broadly-useful skills at the root; keep an area-specific one inside that area.

## The root router CLAUDE.md

The root `CLAUDE.md` is a **thin router, not a dumping ground.** It does three small jobs:

1. **Says who this workspace is for** — one line.
2. **Carries the whole-person/org context** — what they do, their domains/areas, how they like to work; for a team, the roster and roles. (If a separate behavioral note exists, it can pull it in with an `@`-import line like `@docs/how-i-work.md`, which loads that file into context automatically — optional, only if there's enough to warrant a separate file.)
3. **Carries the workspace map** — what the PARA buckets mean here, and a one-line "each area has its own CLAUDE.md — read it when you work there."

Concrete skeleton:

```markdown
# <Person or Org>'s Workspace

<one line: whose workspace this is and what it's for>

## Who / what this is

<the org or person: what they do, their domains/areas, how they like to work.
For a team: who's on it and their roles.>

## Workspace map

Organized with PARA:
- `1-projects/` — time-bound work with a defined outcome.
- `2-areas/` — ongoing responsibilities, no end date.
- `3-resources/` — reference material.
- `4-archive/` — retired projects and areas.

Each project/area holds its own `CLAUDE.md`, `tasks/` (one folder per task,
anchored by `<Task Name> - task.md`), `tasks/completed/`, and `resources/`.
Each area's CLAUDE.md loads when you work in it — read it then.
Workspace-wide skills live in `.claude/skills/`.
```

That's the whole thing. If a project or area needs its own context, give *that scope* its own `CLAUDE.md` — never grow the root one to cover it.

## Scaffolding from scratch

Create the skeleton, then stop — don't pre-build empty project folders:

```bash
mkdir -p <root>/{docs,1-projects,2-areas,3-resources,4-archive,.claude/skills}
```

Then write the root `CLAUDE.md` (skeleton above), filled with the real person/org context. The optional `docs/how-i-work.md` is authored separately if there's enough to warrant it — leave it out otherwise; the root router can carry "how they like to work" inline when it's short.

## Adding a project or area later

```bash
mkdir -p "<root>/1-projects/<name>/tasks/completed" "<root>/1-projects/<name>/resources"
```

(Swap `1-projects` for `2-areas` if it's an ongoing responsibility with no end date.) Give it its own `CLAUDE.md` if it carries context worth Claude knowing when it works there. Optionally add a `<Name>.md` home page for overview and links. The first real piece of work spins up a task folder under `tasks/` — see the tracking-work skill.

## The principle

CLAUDE.md is signal density, not a table of contents — and the *hierarchy* is the memory. Keep the always-loaded root lean, give each area its own scope context, push detail down into the folder where the work lives, and let PARA make "where does this go?" a question with one obvious answer. Get that right and Claude knows the person from the first prompt of every session, without anyone re-explaining a thing.
