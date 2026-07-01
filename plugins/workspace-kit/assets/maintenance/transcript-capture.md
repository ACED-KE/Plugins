<!--
  workspace-kit maintenance doc — transcript-capture. INSTALLER-FACING SPEC.
  This is the spec the /workspace-kit:setup installer reads to wire up saving session transcripts into the
  user's workspace, and that the tidying-workspace skill calls as its first step each night.
  Do NOT copy this file into the user's workspace — the user's plain-English reference for transcript
  capture and the nightly tidy lives in 2-areas/ai-workflow-center/maintaining-and-extending.md.

  IMPORTANT FOR THE INSTALLER: the parser is NOT improvised. A real, tested script ships with this plugin at
  scripts/extract-transcript.py (beside this file). The installer COPIES that script into the user's
  workspace — it does not write or regenerate a parser. The only thing tailored per user is the workspace
  path and the destination folder names. The raw-session JSONL format is undocumented and messier than it
  looks (8+ top-level record types, content carried as typed-block lists, half the "user" lines are actually
  tool results) — re-deriving a parser from prose silently produces garbled or empty notes, so don't. Use
  the bundled script.

  Written in plain English so it's easy for the installer to follow and relay to the user.
-->

# Saving Your Conversations (Transcript Capture)

Every conversation you have with Claude is the real record of what you decided and did. Without somewhere to keep them, they vanish when the chat closes — and so does the reasoning behind your work. This sets up an automatic save so **nothing is lost**: each session lands in your workspace as a readable note you can open, search, and link to.

## The simple idea

Claude already writes down every session on your computer on its own — quietly, in a behind-the-scenes folder (`~/.claude/projects/`), one raw file per conversation. You never see these and they're not pleasant to read directly. **Capturing** them just means: take each of those raw files, turn it into a clean, readable note (who said what, with timestamps), and drop it into your workspace where it belongs.

So the whole mechanism is a small copy-and-tidy step:

- **Read** each raw session file Claude has already saved.
- **Turn it into a readable note** — the conversation laid out as plain text: your messages and Claude's replies, in order, with their times.
- **File it under the right project.** Each session note lands beside the work it belonged to, not in a heap.
- **Skip what's already current.** If a session was saved on a previous run and hasn't changed since, leave it — only new or updated conversations get re-saved.
- **Keep anything you added.** If you opened a saved transcript note and added your own notes or tags at the top, a re-save preserves them rather than wiping them.

That's the entire method — and **you don't assemble any of it.** The turning-a-raw-file-into-a-readable-note part is a small, already-written, already-tested program that ships with this kit. The installer just copies it into your workspace.

## How it's wired up (what the installer does)

The raw session files are deceptively messy inside, so this kit does **not** improvise a reader for them on the fly — it ships a real, tested one and reuses it. Setup is two parts: copy the program in once, then test it once so you can *see* it working before it ever runs unattended.

**1. Copy the bundled script into the workspace.** The installer copies the kit's `scripts/extract-transcript.py` to the user's workspace at:

```
.claude/scripts/extract-transcript.py
```

This is a plain copy, exactly like the other stamped files — no editing, no re-writing the parser. It takes one raw session file and prints a clean, readable transcript:

Use the command that matches the computer:

- **Mac / Linux:** `python3 .claude/scripts/extract-transcript.py <path-to-one-session.jsonl>` — Python already ships on a Mac, nothing to install.
- **Windows:** `py .claude\scripts\extract-transcript.py <path-to-one-session.jsonl>` (or `python` if `py` isn't found). Windows doesn't include Python by default — if it says Python can't be found, install it free from python.org (one click; tick **"Add Python to PATH"**), then run it again.

The script itself is identical on every computer — only the command word (`python3` vs `py`) and the slashes differ.

**2. The capture loop that calls it.** The script handles one file; the surrounding "which files, where do they land" logic is fixed so two runs always produce the same result:

- **Which files:** every `*.jsonl` under Claude's session folder — `~/.claude/projects/` on Mac/Linux, `%USERPROFILE%\.claude\projects\` on Windows.
- **Skip unchanged:** before re-saving a file, compare its modified time to the note already saved for it — if the raw file hasn't changed since, skip it. (Only new or edited conversations get re-written.)
- **Where each note lands — use the `cwd`, never the folder name.** The encoded folder names under `~/.claude/projects/` (e.g. `-Users-you-Documents-...-Rocket-Fuel`) flatten every `/` to `-` and **can't be reversed** back to a real path. Don't try. Instead, read the **`cwd` field** that every session line carries — it's the exact, unflattened absolute path the session ran in. Match that path to the project/area folder inside the workspace, and save the note there under a `transcripts/` subfolder.
- **Note filename:** the session's own id — the raw file's name with `.jsonl` swapped for `.md` (e.g. `63c6e2fe-…-307fb3.md`). Same session always overwrites the same note, never piles up duplicates.
- **Preserve top matter:** if a note already exists and the user added their own lines at the very top, keep those and refresh the conversation below them.

**3. Test it once, in the open, before trusting it to the night.** This is the step that turns "a background thing I can't see" into "a thing I watched work." During setup the installer runs the script **once** against the most recent real session and **shows the user the note it produced** — open it, confirm it reads like an actual conversation (your words, Claude's replies, timestamps), confirm it landed in the right project folder. Only once that note looks right does the capture get folded into the nightly run. If it ever doesn't parse, you find out *now*, on screen, with someone watching — not silently at midnight.

## When it runs — folded into the nightly tidy (the default)

By default, this capture is the **first thing the nightly tidy does**, before it reviews the day. That's deliberate and it's the simplest reliable setup:

- One thing runs once a night, on the schedule you already set (see `schedule-setup.md`). No second moving part, no always-on background watcher humming on your machine, nothing extra to set up or babysit.
- The tidy needs the day's transcripts to know what happened anyway — so capturing them first, then reading them, is the natural order.

The nightly tidy doesn't re-derive any of this — it calls the same copied script on each file, the same way the one-time test did. What you saw work during setup is exactly what runs each night.

## The one gotcha (and why the default avoids it)

There is exactly one thing to be careful of, and the default setup already handles it, so this is just so you understand it:

> **Two things should never try to write the same record at the same moment** — if a background watcher and a nightly job both grab the same file at once, your computer can refuse the write and you get errors in your logs.

The clean way to never hit this is to have **one** process doing the capture, **once** per night — which is exactly the default (capture folded into the single nightly tidy run). Because nothing else is writing those notes at the same time, the conflict simply can't happen. If you were ever tempted to *also* run a constant live watcher on top of the nightly job, don't — pick one. The nightly fold is the recommended one and it's enough.

## What you end up with

A growing, searchable archive of every working session, sitting in your workspace, filed by project, in readable form — so the full trail of how your work happened is always there to revisit, and a fresh Claude can be pointed at it to catch up on exactly what was decided and why. You set it up once (via the nightly schedule), you watch it produce its first note during setup, and then you never think about it again.
