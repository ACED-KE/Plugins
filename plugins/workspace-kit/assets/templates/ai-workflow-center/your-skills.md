<!--
  TEMPLATE — stamped by workspace-kit into
  <user-workspace>/2-areas/ai-workflow-center/your-skills.md
  At stamp time, /workspace-kit:setup fills placeholders and deletes this comment.
  The three skills below (tracking-work, maintaining-conventions, tidying-workspace) are
  the ones workspace-kit always installs — keep them. If setup tailored a skill's name or
  trigger, update the wording here to match what actually shipped.
  Placeholders:
    {{OWNER_NAME}}     — person/team name
    {{TRACKING_HABIT}} — one line on how this person tracks work (matches tracking-work tailoring)
-->
# Your Skills

A **skill** is a repeatable ability you taught Claude once, so it does the thing well every time without you re-explaining. Your workspace came with three already set up. This is what each one does, when it kicks in, and how to add your own.

You never have to "turn these on." Claude reaches for them automatically when the moment fits — that's the point of a good skill: it has a clear "use this when…" trigger built in.

## What you've got

### 1. `tracking-work` — keeps every real task on the rails

**What it does:** the moment you start something non-trivial — a multi-step build, work that'll span more than one sitting, anything that produces something you'll reuse — Claude spins up a single notes file for it (`<Task Name> - task.md`) and keeps it current as the work moves. The top of that file always reads as *what's true right now*; the bottom is a dated log of what happened.

**Why you'll love it:** you can walk away mid-task, come back days later (or hand it to a teammate, or a fresh Claude), and one read tells you exactly where things stand and what's next. Nothing gets lost in a forgotten chat. {{TRACKING_HABIT}}

**When it kicks in:** automatically, whenever work is clearly more than a quick one-off. You don't have to ask.

### 2. `maintaining-conventions` — keeps your memory notes current

**What it does:** as your work evolves, your `CLAUDE.md` notes can drift out of date — a tool changes, a project ships, you start doing something a new way. This skill updates the right note so Claude's picture of you stays accurate. It rewrites the "where things stand now" section in place (rather than piling up stale updates), and when something gets retired it sweeps the other files that mentioned it so nothing points at a ghost.

**Why you'll love it:** this is the self-improvement loop. Your workspace gets *more* accurate over time instead of slowly going stale.

**When it kicks in:** when a milestone ships, a convention or tool changes, or there's new lasting knowledge a future conversation would need.

### 3. `tidying-workspace` — the nightly housekeeper

**What it does:** runs on a schedule (by default, once a night) to keep the whole workspace tidy. It reviews what changed, refreshes the "now" sections of your active work, files away finished tasks, captures your session transcripts so nothing's lost, and leaves you a short "here's what happened / here's what needs your decision" note.

**Why you'll love it:** the workspace cleans up after itself. You wake up to a tidy, current system without lifting a finger.

**The one guardrail, stated plainly:** this skill *reads* freely but only *writes* inside your workspace's own notes. It never sends email, never touches your calendar, never reaches outside the workspace. It's a housekeeper, not an assistant with the keys to everything.

**When it kicks in:** automatically on its schedule. (How that schedule is set up — and how to change it — is in `maintaining-and-extending.md`.)

## How these three fit together

Think of it as a small team that keeps your system healthy:

- **`tracking-work`** keeps each *task* current while you're in it.
- **`maintaining-conventions`** keeps each *area's standing knowledge* current as things change.
- **`tidying-workspace`** sweeps the *whole workspace* on a schedule and tidies what the other two left.

You do the actual work; these three quietly make sure nothing rots, nothing gets lost, and Claude's memory of you stays sharp.

## Adding your own skill

Anytime you find yourself explaining the *same kind of task* to Claude more than once — "here's how I like my weekly update written," "here's how I prep a client call" — that's a skill waiting to be made. Turning it into one means Claude nails it every time without the re-explaining.

The easy way: **just ask Claude.** Say something like *"turn how I write my Monday update into a reusable skill"* and it'll author one properly — with a clear name, a precise "use this when…" trigger, and a lean set of instructions. (Under the hood it follows a proper skill-writing method so the result actually triggers reliably and reads cleanly.)

A couple of things worth knowing when you do:

- **Where it lives decides where it works.** A skill in your root `.claude/skills/` folder is available everywhere. A skill placed inside a specific area only shows up when you're working in that area — handy for keeping area-specific abilities from cluttering everything else.
- **A skill is just a folder with a `SKILL.md` inside.** Like everything else here, it's a plain text file you own and can open, read, and tweak.

When you want to go deeper on authoring good skills, the `creating-skills` ability (part of the kit that set this up) is the reference — but for most things, "ask Claude to make me a skill for X" is all you need.
