<!--
  workspace-kit maintenance doc — schedule-setup.
  INSTALLER-FACING SPEC. The /workspace-kit:setup installer READS this to wire up the nightly run of the
  tidying-workspace skill. Do NOT copy this file into the user's workspace — the user's plain-English
  reference for the nightly tidy lives in 2-areas/ai-workflow-center/maintaining-and-extending.md.
  Written in plain English so it's easy for the installer to follow and relay to the user.
-->

# Setting Up the Nightly Tidy

Your workspace can keep itself current on its own — every night, while you're not working, it reviews the day and brings all the notes up to date (that's the **tidying-workspace** skill). For that to happen automatically, you tell Claude *when* to run it. This page is how.

Setup is one sentence — you just ask Claude in plain English. It needs no terminal and no technical steps at all.

---

## How to set it up — just ask Claude (no terminal)

This is the whole setup. In a normal Claude conversation, with your workspace open, say:

> **"Every day at midnight, tidy my workspace."**

That's it. Claude sets up a scheduled task and shows you one approval box — click approve, and you're done. Pick whatever time suits you ("every day at 6am", "weekdays at 7pm" — anything works); midnight is a sensible default because you're rarely working then.

> **Note for the Claude setting this up:** the nightly run is a *fresh* session — it has no memory of this chat and only knows what its own prompt says, so don't pass through "run my tidying-workspace skill" verbatim (a bare skill name can leave the cold run in the wrong place, find nothing, and fail silently with no error the user ever sees). Write the scheduled task's prompt **self-contained**, mirroring the proven pattern: state the absolute workspace path as the working directory, then give an explicit instruction to read and follow the skill file by absolute path. For example:
>
> > Working directory: `<absolute path to the workspace>`
> >
> > Read and follow `<absolute path to the workspace>/.claude/skills/tidying-workspace/SKILL.md`.
>
> The user still just asks in plain English — you translate that into the self-contained prompt above before creating the task.

**What you should know about how it behaves — three honest notes:**

- **It runs while the Claude app is open.** If your computer and the app are on at the scheduled time (the usual case for a machine you work on daily), it just runs. If the app happened to be closed when the time came, it runs the next time you open the app instead — so nothing is skipped, it just waits for you. For most people on a machine that's usually on, this is completely fine.
- **It uses your computer's clock and timezone.** "Midnight" means midnight where you are. You don't have to do any timezone math.
- **Each nightly run starts fresh.** The scheduled run is its own clean conversation with no memory of the chat where you set it up — it only knows what its own saved instructions say. That's why those instructions spell out your workspace's full location: so the nightly run always knows exactly where to look. You don't need to do anything about this; it's just why it's set up the way it is.

To change the time later, just ask: *"change my nightly tidy to run at 1am instead."* To pause it: *"turn off my nightly tidy."* All conversational — no files, no terminal.

> **Note for the Claude setting this up — if the scheduled task can't be created:** some environments sandbox or block scheduling, so the create call may fail. If it does, **do not fake success and do not move on silently.** Tell the user plainly that the automatic nightly schedule couldn't be switched on here, then **run the tidy once now** so they still see it work end-to-end at least once, and leave them the single plain-English sentence to switch the automatic schedule on later themselves. They must never finish believing a nightly schedule is live when it isn't.

---

## One honest limit — running while the app is fully closed

There's exactly one thing this setup *doesn't* do yet: it can't run on a strict schedule while the Claude app is **completely closed**. It runs while the app is open, and if the app was closed at the scheduled time, it catches up the next time you open it (so nothing is ever skipped — it just waits for you).

For almost everyone, on a machine you use daily, that's a non-issue. The only case it doesn't cover is wanting the tidy to fire at, say, 2am on a night the app is shut. Making *that* reliable means a system-level scheduled job that starts Claude in the background on a timer (a "launch agent" on Mac, a Task Scheduler job on Windows) — a real technical setup with its own failure modes, not a one-line paste, and not something to hand a non-coder. So this version deliberately doesn't ship it. If you genuinely need it down the line, it's a separate, deliberate setup to take on then — not part of the simple flow here.

---

## The last-run marker (you don't have to do anything here)

However you schedule it, the tidy keeps a tiny marker file noting when it last ran, so each night it knows what "since last time" means. It lives at `2-areas/ai-workflow-center/.last-tidy` and holds just one line — the last run's timestamp. The tidying-workspace skill manages this marker itself — it's mentioned only so that if you ever see that file, you know what it is and can leave it alone.

---

## In short

Say the one sentence, click approve, done — no terminal, no jargon, and it covers the normal case completely. The only thing it doesn't do is run while the app is fully closed, and for a machine you use daily that never matters.
