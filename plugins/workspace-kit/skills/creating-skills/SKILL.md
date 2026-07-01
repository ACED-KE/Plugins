---
name: creating-skills
description: Use when authoring a new skill or sharpening an existing one — capturing a repeatable capability, workflow, or piece of know-how so Claude loads it automatically instead of being re-told each time; also when the workspace installer stamps and tailors a skill (tracking-work, maintaining-conventions) and needs the quality bar.
---

# Creating Skills

A **skill** is how you teach Claude a repeatable capability — a procedure, a domain, a recurring way of working — so it loads automatically when it's relevant instead of being re-explained every time. Think of it as a recipe Claude reaches for on its own. Skills live in `.claude/skills/<skill-name>/SKILL.md` in your workspace, and the folder name *is* the skill's name.

You almost never need to invent the *format* of a skill from scratch. A SKILL.md is just a markdown file with a short frontmatter header — the judgment below is what makes one actually good. And if you ever want to author a skill from scratch later, an optional authoring tool can scaffold it for you (see the bottom of this skill); you don't need it to follow the bar here.

This skill's job is to add the small amount of judgment that makes the difference between a skill that quietly rots and one that earns its place.

## What makes a skill worth having (the residual)

- **Capture what's genuinely repeatable, not everything.** A skill earns its place by saving real future work. If you'd only ever do it once, don't make a skill — leave it as a note.
- **The `description` is the trigger — write it as "Use when…".** Claude decides whether to load a skill almost entirely from this one line. Be concrete about the *situations* it fires in — the tasks, the symptoms, the moments — in the third person ("Use when…", not "I can help you…"). **Describe when to use it, not what it does** — don't summarize the steps, or Claude follows the summary and skips reading the skill. A vague description means the skill silently never loads when you need it, which is the most common way a good skill fails.
- **Name it for what it does, lowercase-and-hyphenated, matching the folder.** `creating-skills`, not `Skill Creation`; `tracking-work`, not `task_helper`. A verb-led, "doing" name (often ending in *-ing*) reads as the action it performs. The directory name and the `name:` field must match.
- **Verify, don't assume.** Before you write down how a tool, file, or system behaves, *check it* — run it, read the live docs, test the edge. Skills that encode assumed behavior mislead every future session that trusts them. Write only what you've confirmed; mark anything uncertain as uncertain.
- **Keep it lean.** One skill per coherent capability. The whole `SKILL.md` loads into context when the skill fires, so every extra paragraph is a real cost paid on every use. Cut padding. Long reference material goes in a separate file *beside* `SKILL.md`, not in the body.
- **Point to live sources, don't copy them.** If a skill leans on external docs, link or route to them and capture only the residual the source can't carry — your corrections, your conventions, one worked example. A self-contained copy of someone else's docs goes stale the day they update; a thin router stays alive.
- **Refer to other skills by name, never by `@path`.** Write "Use the `bootstrapping-workspace` skill" — not an `@`-link. An `@`-link force-loads the whole file immediately and burns context you may not need; a plain name lets Claude load it only when it's actually time.
- **Prove it by use, not by reading.** The real test of a skill is whether a *fresh* Claude session, with no memory of writing it, can do the task from the skill alone. Not whether it reads well to you. When in doubt, open a clean session and try — that single test catches more problems than any amount of re-reading.

## Where skills live

Skills go in `.claude/skills/<skill-name>/SKILL.md` at the workspace root, which makes them reachable across the whole workspace. A skill placed inside a specific area's folder is only reachable when that area is open — useful for scoping a capability to where it belongs. (Skills can also ride inside a plugin for sharing with other people — that's a later step, only if you ever want to distribute one.)

## For the workspace installer

When `/workspace-kit:setup` stamps and tailors a skill into the user's workspace — `tracking-work`, `maintaining-conventions` — it **copies them straight from the bundled templates** and tailors the wording to the user. No authoring tool is needed or used at setup time: don't run `skill-creator`, `/plugin install`, or any marketplace command to stand these up — that would drop terminal jargon on a non-coder mid-flow, and they aren't required. The agent itself holds each stamped skill to **this** bar before writing it: a precise "Use when…" trigger that fires without reminders (keep `tracking-work`'s trigger broad — it must fire reliably), a lowercase-hyphenated name matching its folder, a lean intent-driven body, no copied external docs, and references to other skills by name. A stamped skill that doesn't clear this bar isn't done.

## Optional, later: authoring your own skill from scratch

You don't need any tool to make a good skill — **the bar above *is* the method.** It's the same discipline strong skill authors use: the superpowers `writing-skills` approach — write the skill, then prove it by having a *fresh* Claude session do the task from the skill alone. That methodology isn't dev-only; it's how *every* good skill gets written, whatever the domain, and it's already baked into the steps above. Lead with the method — it's the part that matters.

Separately, if you ever want a tool to *draft the file's scaffolding* for you, Anthropic ships an optional `skill-creator` — but it's **just a scaffolder**, not the methodology, and not needed for anything here. It isn't installed by default; the simplest way to add it is to ask Claude to "add the skill-creator." A nice-to-have for your own authoring later, never a dependency for the workspace setup.
