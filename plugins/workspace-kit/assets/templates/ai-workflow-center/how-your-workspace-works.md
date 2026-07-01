<!--
  TEMPLATE — stamped by workspace-kit into
  <user-workspace>/2-areas/ai-workflow-center/how-your-workspace-works.md
  At stamp time, /workspace-kit:setup fills every {{PLACEHOLDER}} from the workspace it
  just built and deletes this comment. The {{YOUR_AREAS_LIST}} block should be rewritten
  to show the person's REAL areas, not the example — this doc is only "magical" if it
  describes their actual setup.
  Placeholders:
    {{OWNER_NAME}}        — person/team name
    {{WORKSPACE_PURPOSE}} — one line on what this workspace is for
    {{YOUR_AREAS_LIST}}   — the real areas/projects created, as a short bulleted map
    {{TRACKING_HABIT}}    — one line on how this person tracks work (from the interview)
-->
# How Your Workspace Works

A plain-language tour of the system {{OWNER_NAME}} just set up. No jargon. By the end you'll understand *why* Claude suddenly seems to know you — and where everything lives.

## The one idea: Claude has no memory, so we gave it one

Out of the box, Claude forgets everything between conversations. Every chat starts from zero — it doesn't know your company, your projects, or how you like things done. You'd have to re-explain yourself every single time.

Your workspace fixes that with one simple trick: **special notes files that Claude reads automatically.**

These files are called **`CLAUDE.md`** (just a text file with that exact name). Whenever Claude opens a folder, it quietly reads the `CLAUDE.md` sitting there first — before doing anything else. So if that file says "this is Maya's marketing work, she writes in a warm direct voice, the brand colors are X and Y," Claude *starts the conversation already knowing all of it.* You never had to repeat yourself.

That's the whole foundation. Everything else is just doing this well.

## How the memory nests (this is the clever part)

You don't dump everything into one giant notes file. You spread it across a few, arranged like nesting boxes — and Claude reads all the relevant ones automatically, from the outside in.

```
your workspace
│
├── CLAUDE.md ............ the ROOT note: who you are, your company,
│                          your areas, how you like to work.
│                          Read in EVERY conversation.
│
└── 2-areas/
    └── marketing/
        ├── CLAUDE.md .... the AREA note: just the marketing-specific
        │                  stuff. Read only when you're working in marketing.
        │
        └── campaigns/
            └── CLAUDE.md  a DEEPER note: details for one slice of marketing.
                           Read only when you go that deep.
```

Why nest instead of one big file? Two reasons, and they're the reason this feels effortless:

1. **Claude only loads what's relevant.** Work on a marketing task and it reads the root note (the whole-you context) *plus* the marketing note — but not your finance details or your client notes. It walks in knowing exactly the right things, not everything at once.
2. **The big stuff stays in one place.** Your company name, your voice, your top-level rules live in the *root* note, written once. Every area inherits them automatically. Change your company's one-liner in the root note and every conversation, everywhere, picks it up.

The rule of thumb: **broad-and-permanent goes high (the root note); specific-and-local goes deep (the area or sub-folder note).** Keep each note lean — a tight, high-signal page beats a sprawling one Claude has to wade through.

## The second tool: skills (repeatable abilities)

`CLAUDE.md` notes are what Claude *knows*. **Skills** are what Claude can *do* — a repeatable job, saved once, so Claude doesn't have to be re-taught it.

A skill is a small instruction file that says "when this kind of task comes up, here's how to do it well." Your workspace came with a few built in — like one that tracks your work automatically and one that keeps your notes current. (The full list and what each does is in `your-skills.md`.)

Skills also respect the nesting idea:

- A skill in the **root** `.claude/skills/` folder is available **everywhere**, in every conversation.
- A skill placed **inside an area** is only reachable **when you're working in that area** — so a "marketing-report" skill doesn't clutter up your finance work.

Same principle as the notes: global stuff lives at the top, specific stuff lives where it's used.

## Your actual setup

Here's how *your* workspace is laid out — not an example, the real thing:

**What this workspace is for:** {{WORKSPACE_PURPOSE}}

**The four folders (this is PARA — a simple, proven way to organize):**

- **`1-projects/`** — things with a finish line. "Launch the new site," "close the Q3 round." When a project is done, its whole folder moves to the archive.
- **`2-areas/`** — ongoing responsibilities with no finish line. "Marketing," "finance," "client relationships." These persist.
- **`3-resources/`** — reference material you reach for but isn't tied to one project. Templates, research, saved docs.
- **`4-archive/`** — finished projects and retired areas. Out of the way, but never deleted.

The line that decides projects-vs-areas: **a project ends; an area doesn't.** "Run the webinar" ends. "Marketing" doesn't.

**Your areas and projects right now:**

{{YOUR_AREAS_LIST}}

Each area or project holds its own `tasks/` folder (one folder per task, anchored by a `<Task Name> - task.md` file), a `tasks/completed/` for finished ones, and a `resources/` folder for reference specific to that work.

**How your work gets tracked:** {{TRACKING_HABIT}} — Claude keeps a single up-to-date `task.md` for each real piece of work, so anyone (including a future you, or a fresh Claude) can pick it up cold and know exactly where it stands. (More in `your-skills.md`.)

## Why it feels magical (and isn't)

There's no AI black box here. When Claude "knows" your company, it's because it read your root note. When it picks up a half-finished task perfectly, it's because the task note said where things stood. When it writes in your voice, it's because your voice is written down in a file it read.

The magic is just **good notes, in the right places, read automatically.** Which means you're always in control: every bit of what Claude "knows" is a plain text file you can open, read, and change. Nothing is hidden from you.

## When something's off

If Claude ever gets something wrong about you or your work — wrong voice, stale fact, missing context — it's almost always because a note is out of date. The fix is never mysterious: find the right `CLAUDE.md`, fix the line (or just tell Claude "update my marketing note to say…"). The next conversation picks it up.

Keeping those notes current is a job in itself — and your workspace handles most of it for you automatically. That's what `maintaining-and-extending.md` covers next.
