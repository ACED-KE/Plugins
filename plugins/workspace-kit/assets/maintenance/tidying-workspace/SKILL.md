<!--
  workspace-kit stamped template — tidying-workspace skill.
  This file is copied into the user's .claude/skills/tidying-workspace/SKILL.md by /workspace-kit:setup,
  and is what the nightly schedule (see ../schedule-setup.md) runs. It is written as a finished, working
  skill: stamped untouched, it already works. The installer lightly tailors only the area/folder names and
  the "how we track" vocabulary to match this user — it does NOT change the loop or the guardrail.
  Strip this comment block before stamping into the user's workspace.
-->
---
name: tidying-workspace
description: Use when running the nightly tidy-up of this workspace, or any time someone says "tidy up", "clean up the workspace", "catch the notes up", or "do the housekeeping". Reviews everything that changed since the last run, rewrites each active area's status notes so they're true right now, files away anything finished, and leaves one short human-facing summary. Reads freely; writes only inside this workspace's own notes — never touches mail, calendars, or anything outside.
---

# Tidying Workspace

This is the housekeeper that keeps the whole workspace honest while you sleep. It runs once a night (set up by the schedule — see the maintenance docs), looks at what you actually did that day, and brings every notes file up to date so that tomorrow morning Claude already knows what happened. You never have to remember to do it, and you never have to re-explain yesterday.

The whole job in one line: **leave every `CLAUDE.md` and task file reading as if it were written this evening — accurate, current, nothing stale.**

## The one hard rule — read this first, every run

> **This skill reads anything it needs, but it writes ONLY inside this workspace's own notes and folders. It never sends an email, never edits a calendar, never posts a message, never touches anything outside the workspace. No exceptions.**

Housekeeping is a safe, contained job *because* it can only tidy your own files. If a run ever feels like it wants to reach outside — to "just send a quick update" or "fix" something elsewhere — that's the signal to stop, not proceed. The trust this whole system earns rests on this rule holding.

## The loop, in order

Run these steps top to bottom. Each one orients before it acts.

**1. Catch up on the day — sync the transcripts first.**
Before anything else, capture the day's conversations into the workspace so nothing is lost. Follow the transcript-capture method (see `transcript-capture.md` in the maintenance docs) — it copies each session into the workspace as a readable note. Then *read* the new ones. The transcripts are the record of what was actually done today; they're how this skill knows what changed without you telling it.

**2. Find what moved since last run.**
A small marker file records when the tidy last ran: `2-areas/ai-workflow-center/.last-tidy`, holding a single line — the last run's local timestamp in ISO 8601 (e.g. `2026-06-16T00:00:12`). You keep it updated in the final step.

- **If the marker is missing** (the very first run, or someone deleted it): don't abort and don't skip. Treat "since last run" as the start of today (local midnight) and do a normal pass over what changed today, then create the marker in step 7. Never read "no marker" as "nothing to do."
- **If it's there:** read its timestamp, then find which folders and files changed since then by comparing each file's last-modified time (mtime) against it — the active projects and areas, the task files touched today. You only need to work on what moved; untouched corners are already current and stay untouched.

**3. Bring each active scope's "now" up to date — rewrite it in place.**
For every area or project that saw work today, open its `CLAUDE.md` and find the part that describes where things stand right now (the "Current State" / "NOW" section). **Rewrite that section from scratch so it reads as true this evening.** Same discipline you use everywhere in this workspace: the current snapshot is a single fresh paragraph, not a stack of dated updates. The old version of the state doesn't get crossed out and left on top — it moves down into a dated history note (or is simply dropped if it no longer matters). A cold reader opening that file tomorrow should see what's true *now* in the first screenful, never have to reconstruct it from five stacked updates.

Do the same for any task file that was worked on: its live-state section gets refreshed to match reality, the day's work gets a dated entry at the top of its session log.

(This "rewrite the now in place, push the old version down" move is the same one the tracking-work skill uses on task files and the maintaining-conventions skill uses on area notes. It's the single habit that keeps the whole workspace current — you've met it before.)

**4. Cut the dead before you add the new.**
Stale beats missing for causing confusion, so clear it out first:
- A tool, convention, or decision that got *replaced* today means every note still describing the old way is now pointing at a ghost. Find those mentions and fix them — that's real work, not an observation.
- A problem that got *solved* today moves out of "currently broken" and into the history note, marked resolved and with the fix recorded (so no one re-solves it).
- A finished task's folder moves into its project's `completed/` area; a whole finished project or area moves to `4-archive/`. Done work shouldn't sit in the live tree looking active.
Only after the dead references are gone do you write the new state — otherwise the file carries both and a reader can't tell which is true.

**5. Compound the day's lessons into one-liners.**
If the day produced a durable lesson — "exports fail if you run two at once," "this client prefers milestone billing" — fold it into the right note as a single tight line (a rule, a gotcha), at the level it's true for. A whole-workspace lesson goes high; a one-area lesson goes in that area. Keep these append-only in the area's history/gotchas note; never prune them.

**6. Leave the human two short things.**
End every run by adding **one dated entry at the top** of `2-areas/ai-workflow-center/system-log.md` (newest first — above the existing entries, never overwriting them). This is the one fixed place the person looks each morning to see that last night ran and what it found. Write it in plain language, with these two parts:
- **"What happened" — a few lines.** What you tidied, what moved, what's now current. So the person can glance and trust the system worked, without reading every file.
- **"Needs your decision" — a short list, only if there is one.** Anything you could *not* settle on your own: a fork only the human knows the answer to, a fact the notes can't confirm, a call that's theirs to make. Keep this honest and short — most nights it's empty, and an empty list is a good night. Never guess to make it look complete; surface the genuine fork instead.

**7. Stamp the marker and stop.**
Write the current local time into `2-areas/ai-workflow-center/.last-tidy` as a single ISO 8601 line (replacing whatever was there, or creating the file if this was a first run). That's how tomorrow's run knows where "since last time" begins. Then stop — the job is done.

## What "good" looks like

A clean run leaves the workspace so that a fresh Claude — or the human after a week away — can open any active file and instantly know the true current state, with no stale lines, no ghost references to retired things, and one plain summary of what changed. If every touched file passes that single cold read, the tidy did its job.

## What to never do

- Never write outside the workspace's own notes (the hard rule above).
- Never invent a state you can't point to — if the transcripts don't show it happened, don't claim it did. Evidence before assertion.
- Never stack a dated "UPDATE" block on top of a current-state section. Rewrite the section; push the old version down.
- Never delete a decision or a recorded lesson — those are permanent. Only *current state* gets overwritten; history is kept.
- Never reorganize or "improve" things that didn't change today. Tidying is keeping the record true, not redesigning the workspace.

## How this gets run

A nightly schedule runs this skill automatically — see `schedule-setup.md` in the maintenance docs for how that's set up (it's a one-time, plain-English request to Claude, no terminal needed). You can also just say "tidy up the workspace" any time and it runs the same loop on demand.
