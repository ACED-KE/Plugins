<!--
  workspace-kit template — area.CLAUDE.md
  This is a TEMPLATE the installer stamps into each area or project folder, saved there as
  plain `CLAUDE.md`. Claude reads it automatically whenever it's working inside this
  folder — so it only costs context when it's actually relevant. That's why it can carry
  more detail than the root file: it loads on demand, not every session.

  One of these per real area of responsibility (marketing, ops, a specific client, etc.)
  or per project. The installer fills the <PLACEHOLDER>s from the setup conversation.
  Strip this comment and the other authoring-note comments before saving.

  AUTHORING RULES:
  • Carry only the DELTAS this scope needs — what's different or specific HERE. Don't
    repeat whole-company context that already lives in the root CLAUDE.md.
  • Be specific. Name the real tools, people, and standards this area uses.
  • Keep it lean — aim under ~200 lines. Push deep history/rationale into depth notes
    under this folder's resources/memory/ (decisions.md, gotchas.md, timeline.md).
  • The "Where things stand" section is a SNAPSHOT of now — rewrite it in place as
    reality changes (same discipline as a task file's live state). Never stack dated
    "update" blocks on top of it; demote old state into a depth note.
-->

# <Area or Project Name>

<ONE LINE: what this area/project is and why it exists. e.g. "Everything for our marketing — content, campaigns, the website, and the brand voice." or for a project: "Launching the new pricing page — ends when it's live.">

## What this is
<!-- 2–4 lines: the scope of this area/project. What's in it, what's not. If it's a
     project (has a finish line), say what "done" looks like and roughly when. -->
- **Scope:** <what this covers — and what it explicitly does NOT.>
- **Outcome (projects only):** <what shipping looks like — delete this line for an ongoing area.>

## How things are done here
<!-- The local playbook: the conventions, tools, standards, and habits specific to THIS
     area. This is the highest-value part — it's what a fresh Claude needs to do the work
     the way you'd want it done. Name real tools and real standards. -->
- <convention / standard — e.g. "All posts go to drafts first; nothing publishes without a review.">
- <tool / where things live — e.g. "Campaign assets live in resources/; the live copy is in Google Docs, linked from each task.">
- <voice / quality bar specific to this area, if it differs from the root.>
- <anything a newcomer would get wrong without being told.>

## Where things stand
<!-- A present-tense SNAPSHOT of the current state of this area/project. Date it. Rewrite
     it in place when things change — do not append dated updates here. Keep it to what's
     true and active NOW: what's in flight, what's blocked, what's next. -->
*As of <YYYY-MM-DD>:* <what's currently active, in progress, or blocked. The one or two
things a person picking this up today would need to know. Delete and rewrite this whenever
the situation changes — it should always read as true today.>

## Depth notes
<!-- Pointers to the append-only history for this area. The installer creates resources/memory/
     lazily — only mention the files that actually exist. These keep the file above lean:
     the heavy "why we chose X" and "the thing that bit us" detail lives here, not above. -->
- Decisions and their reasons → `resources/memory/decisions.md`
- Things that bit us / gotchas → `resources/memory/gotchas.md`
- How this area evolved → `resources/memory/timeline.md`

<!--
  Vision — human-authored zone. Anything in this section is written BY THE USER and
  reflects their intent and direction for this area. Claude does not rewrite or invent
  content here; it only reads it. Delete the block if the user has nothing to put here yet.
-->
<!-- Vision: human-authored — Claude reads, never edits -->
## Vision
<the user's own words on where this area is headed, or delete this whole block>
