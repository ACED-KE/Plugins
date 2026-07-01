<!--
  TEMPLATE — stamped by workspace-kit into
  <user-workspace>/2-areas/ai-workflow-center/maintaining-and-extending.md
  At stamp time, /workspace-kit:setup fills placeholders and deletes this comment.
  The schedule wording should match what was actually wired up (Scheduled Tasks vs. system
  scheduler). Default is Scheduled Tasks — keep that unless setup did the upgrade path.
  Placeholders:
    {{OWNER_NAME}}    — person/team name
    {{SCHEDULE_TIME}} — when the nightly tidy runs (e.g. "every night at midnight")
-->
# Maintaining and Extending Your Workspace

The practical how-to. Most of the upkeep happens automatically — but when you *do* want to change something (add an area, fix a stale note, grow into a new capability), this is the page that walks you through it. Plain steps, no terminal required for any of it.

The golden rule for all of this: **when in doubt, just ask Claude in plain English.** Everything below is something you can describe ("add a new area for my podcast," "my marketing note is out of date") and Claude will do it correctly, because the abilities to do these things are already part of your workspace.

## Keeping your memory notes current

Your `CLAUDE.md` notes are what make Claude "know" you — so when reality changes, they need to keep up. You almost never have to do this by hand: the `maintaining-conventions` skill handles it, and the nightly tidy-up catches the rest. But if you ever want to nudge it yourself:

- **Quick fix:** open the relevant `CLAUDE.md` and edit the line. It's plain text. Root note for whole-you facts; the area's note for area-specific stuff.
- **Or just say so:** *"Update my finance note — we switched from spreadsheets to the new tool."* Claude updates the right file, in the right place, the right way.

The one habit that keeps notes healthy: the "where things stand now" section is meant to be a **single current snapshot, rewritten in place** — not a pile of stacked updates. Claude follows this automatically; if you edit by hand, do the same. Fix the line so it reads as true *now*, and let the history live in the dated logs at the bottom of the file.

## How the nightly tidy-up works

Once a night ({{SCHEDULE_TIME}}), the `tidying-workspace` skill runs on its own and:

1. Captures your recent session transcripts into the workspace, so no conversation is ever lost.
2. Reviews what changed and refreshes the "now" sections of your active work.
3. Files finished tasks away into their `completed/` folders.
4. Rolls up any corrections into your notes so the same mistake doesn't recur.
5. Leaves you a short summary — *what happened* and a separate *what needs your decision* list.

It only ever **reads** widely and **writes** inside your own workspace notes. It will not email anyone, change your calendar, or reach outside the workspace. Full stop.

**One thing to know about the schedule:** by default it runs through Claude's own built-in scheduling, which means it runs while the app is open. If your machine was asleep or the app was closed at the scheduled time, it simply runs the next time you open up — no harm done, just a touch later. For most people that's perfectly fine. (If you ever genuinely need it to run with the app *closed*, there's a sturdier option — see "Later upgrades" below.)

**To change when it runs:** just ask — *"run my tidy-up at 6am instead of midnight."* To pause it: *"stop the nightly tidy-up."*

## Adding a new area or project

When a new ongoing responsibility shows up (→ an **area**) or a new piece of work with a finish line (→ a **project**), you give it a home and its own memory note. Easiest path: *"set up a new area for my podcast"* — Claude creates the folder, its `tasks/` and `resources/` sub-folders, and a starter `CLAUDE.md` for it, then asks you the few things it needs to know to fill that note in.

The choice that matters: **does this work end?** If yes, it's a project (`1-projects/`); when it's done, the whole folder moves to `4-archive/`. If it just persists, it's an area (`2-areas/`).

Once it exists, the first real task inside it spins up its own `task.md` automatically (that's `tracking-work` doing its thing).

## Bringing in more context

The more Claude knows, the more useful it is — and you can feed it more anytime. Drop a document, a recording, a deck, or a link into the right folder and say *"read this and fold it into my notes."* Claude reads it and files what matters into the right level of your memory: company-wide facts go up to the root note, area-specific facts go into that area's note. Your system gets smarter the more you give it.

## Later upgrades (only if you ever want them)

Your setup is complete and self-running as-is. These are optional, and none of them are needed for day-to-day work:

- **A sturdier schedule.** If you need the nightly tidy-up to run even when the app is fully closed, Claude can set up a system-level schedule. It writes the file for you; you paste one command once. Only worth it if app-closed runs genuinely matter to you.
- **Live connections (MCPs).** Claude can plug into outside tools — your email, calendar, a database — through connections called MCPs. They're powerful but entirely optional, and your whole memory system works without a single one. Add them later, one at a time, if and when a specific need shows up.
- **More skills.** Anytime a kind of task repeats, turn it into a skill (see `your-skills.md`). Your capability grows as your habits do.

## The log of changes

Every meaningful change to your system gets a one-line entry in **`system-log.md`** (right beside this file) — when an area was added, a skill was created, a convention changed. It's your system's own history, so you (or anyone you bring in) can see how it grew and why. The nightly tidy-up and Claude both add to it as things change; you can read it anytime to see the story of your workspace.
