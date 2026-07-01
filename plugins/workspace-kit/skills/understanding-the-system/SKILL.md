---
name: understanding-the-system
description: Use when explaining to a non-coder why this workspace makes Claude "know" them — how CLAUDE.md memory files work, how they nest from the root down to each area, why skills live where they're used, and what's essential versus optional. Invoked first by the setup flow to orient the user before anything is built, and any time someone asks "how does this actually work?" or "why does Claude remember my stuff?"
---

# Understanding the System

This skill teaches the **why** behind the whole workspace, in plain language, for someone who does not code. Read it (or walk a user through it) before building anything. Once a person *gets* the idea here, every later step — the folders, the skills, the nightly tidy — stops feeling like magic words and starts feeling obvious.

There is really only one idea, and it has three parts: **Claude forgets, memory files fix that, and the files nest.** Everything else follows.

## 1. The problem: Claude starts every conversation as a stranger

Open a fresh chat with Claude and it knows nothing about you. Not your company, not what you do, not how you like things done, not what you worked on yesterday. It's brilliant, but it's brilliant *cold* — like hiring a sharp new assistant who has total amnesia at the start of every single day. You'd spend the first ten minutes of every conversation re-explaining who you are.

That re-explaining is the tax this whole system removes.

## 2. The fix: a notes file Claude reads on its own

The fix is a plain text file with a special name: **`CLAUDE.md`**. (It's just a notes file — nothing technical inside, you can read and edit it like any document.) The rule is simple and it's the whole trick:

> **Whenever Claude opens a folder, it automatically reads the `CLAUDE.md` sitting in that folder first — before you say a word.**

You never have to point at it or ask. It just happens. So if your `CLAUDE.md` says "I run a boutique consultancy, I write in a warm direct voice, I bill in milestones, never cc the client's assistant" — Claude knows all of that the moment you start, every time, forever. The amnesia is cured by leaving Claude a note it always reads.

**Analogy:** think of `CLAUDE.md` as the briefing folder you leave on the new assistant's desk. They read it before they start. You write it once; they're up to speed every morning.

## 3. The real magic: the notes nest

Here's the part that makes this powerful rather than just convenient. You don't write *one* giant notes file. You write **a small one at each level**, and they stack.

```
your-workspace/
├── CLAUDE.md          ← the big picture: who you are, your company, your voice
├── 2-areas/
│   ├── marketing/
│   │   └── CLAUDE.md  ← just marketing: your channels, your tone, your cadence
│   └── finance/
│       └── CLAUDE.md  ← just finance: how you invoice, your fiscal year
```

When you sit down to work on marketing, Claude reads **both** the big-picture file at the top **and** the marketing file inside that folder. The top one tells it who you are; the inner one tells it how *this corner* of your world works. Working in finance instead? It reads the top file plus the finance file. It always gets the whole picture, layered exactly to where you're standing.

**Analogy:** it's like a building directory. The lobby board tells you what the company is. The sign on the marketing floor tells you how marketing runs. You read the lobby board once and then the floor sign for wherever you get off the lift — you never re-read everything from scratch.

This is why a well-built workspace makes Claude feel like it *knows* you: it's not one of them remembering, it's the right notes loading automatically for wherever you happen to be working. The nesting goes as deep as you need — a big project inside an area can have its own `CLAUDE.md` too — but most people only ever need two levels: the top, and one per area.

**One rule keeps it healthy:** keep each note lean. The top file is loaded *every single time*, so it earns its keep only with the things that are always true (your company, your voice, your hard rules). Anything that only matters in one corner goes in *that corner's* file, where it loads only when you're there. Detail flows downward, toward where it's used. A bloated top file is the one common way this goes wrong — when in doubt, push it down a level.

## 4. Skills: abilities that live where you use them

The notes give Claude **knowledge** about you. **Skills** give it repeatable **abilities** — a saved way of doing a recurring job well, so you don't re-explain the method each time. "How I run a weekly review," "how I draft a client proposal," "how I tidy up my files" — each can be a skill, written once.

Skills follow the same live-where-they're-used logic as the notes, and scope is the only thing to understand:

- A skill in your **workspace's top `.claude/skills/` folder is global** — reachable from anywhere, in any conversation. Good for things you do all over the place (tracking your work, keeping notes current).
- A skill placed **inside one area is local to that area** — Claude only reaches for it when you're working in that area. Good for a method that only makes sense in one corner (a sales-call follow-up that's meaningless in your finance work).

**Analogy:** global skills are the tools on your main workbench — always within reach. Area skills are the specialist tools kept in the room where that work happens. You don't clutter the whole house with a tool you only ever use in one room.

You don't have to write skills by hand. This system sets up the important ones for you, and you can ask Claude to make more any time. (Authoring a good one has its own method — that's the **creating-skills** skill's job.)

## 5. What's essential, and what's just a nice-to-have

Be clear on this so nothing feels intimidating and nothing important gets skipped:

- **The notes (`CLAUDE.md` hierarchy) and the skills are the heart of it.** That combination *is* the system — it's what makes Claude know you and work your way. Get this right and everything works, with nothing else needed.
- **Connectors to outside tools (called "MCPs") are optional extras.** They let Claude reach into things like your calendar or a database. They're genuinely useful when you have them, but they can be fiddly to set up, and plenty of people can't get one at all. **Nothing in this system depends on them.** If you never add a single one, your workspace still works completely. Treat them as "later, maybe," never as "required."

If you remember one sentence from this whole skill: **the memory — your notes plus your skills — is the system; everything else is optional.**

## 6. One worked example, start to finish

To make it concrete, here's the same context landing in two different places:

- You drop your **company pitch deck** into the workspace and ask Claude to take it in. The deck is about *the whole company* — what you do, who you serve, your positioning. So it belongs in the **top `CLAUDE.md`**. Now every conversation, in every corner, starts already knowing your company.
- You paste a **link to a marketing article** you want reflected in how you write campaigns. That's not whole-company context — it only matters for marketing. So it goes into **`2-areas/marketing/CLAUDE.md`**. Now when you work on marketing Claude applies it, and when you work on finance it doesn't clutter the picture.

Same move both times — *put the context at the level it's true for.* Whole-you context goes high; corner-specific context goes in the corner. That single instinct is the whole filing system, and it's what the setup flow builds with you.

## Where this hands off

Once the user understands the above, the **bootstrapping-workspace** skill takes over to actually lay out the folders and write the notes (it has the recommended folder picture — show them that next). Skill authoring is the **creating-skills** skill. This skill's only job is to make the *why* land first, so everything that follows feels obvious instead of magical.
