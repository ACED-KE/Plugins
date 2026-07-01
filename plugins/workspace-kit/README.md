# workspace-kit

**One guided command sets up your entire Claude Code workspace — so Claude actually knows you and your work, and keeps itself tidy on its own.**

workspace-kit isn't a pile of tools you have to learn. It's an **installer**. You run it once, answer a few warm questions, and it builds a complete, self-running workspace behind the scenes — tailored to how *you* work. Easy on the front, rich underneath.

## Who it's for

Knowledge workers who want Claude Code's power without writing a line of code — founders, consultants, VC and ops folks, creators, executive assistants. Solo, or a whole team. If you've ever wished Claude could just *remember* your company, your projects, and how you like things done — without re-explaining yourself every single chat — this is that.

No terminal skills required. You answer; it builds.

## Why this exists

Claude forgets everything between conversations. Every chat starts cold. The fix is a kind of memory built into Claude Code itself — special notes files (`CLAUDE.md`) that Claude reads automatically, and skills that give it repeatable abilities. Set up well, they make Claude walk into every session already knowing you.

The trouble is that wiring all that up *well* is a project in itself. workspace-kit does it for you, the right way, in one conversation.

## What you get

Run the one command and you walk away with:

- **A memory that makes Claude know you.** A tidy hierarchy of `CLAUDE.md` notes — your whole world at the top, each area of your work in its own note below — that Claude reads automatically. Built from *your* real context: drop in a deck, a recording, or a link and it gets filed into the right place.
- **A clean folder structure.** Organized the way you actually think (PARA by default — Projects, Areas, Resources, Archive — adapted to you if you work differently).
- **Work that tracks itself.** A `tracking-work` skill that keeps a living note for every real task, so you (or a teammate, or a future you) can pick anything up cold and know exactly where it stands.
- **A memory that stays current.** A `maintaining-conventions` skill that updates your notes as things change, so Claude never works off stale facts.
- **A manual for your own system.** A small "AI Workflow Center" that explains, in plain language, how your setup works and how to grow it — written about *your* actual workspace, not a generic guide.
- **A back-end that hums on its own.** A nightly tidy-up that refreshes your notes and saves your session history automatically — so nothing rots and nothing gets lost.

## Install

Download or clone this folder to your machine, then start Claude Code with it loaded:

```
claude --plugin-dir /path/to/workspace-kit
```

Then run `/workspace-kit:setup` inside that session (see below).

Once we publish to a marketplace, you'll be able to install it like this instead (not live yet):

```
/plugin marketplace add <org>/workspace-kit
/plugin install workspace-kit
```

## Run it

In the folder where you want your workspace to live, run:

```
/workspace-kit:setup
```

That's the whole thing. It walks you through it one calm step at a time — first teaching you *why* it works, then learning how you work, then building everything. No jargon, nothing to configure, nothing you can break. Just answer the questions and watch your workspace appear.

## The philosophy

- **Easy front-end, rich back-end.** You experience a friendly conversation. A real, capable system gets built behind it.
- **Built for Claude Code's memory.** The whole point is Claude Code's `CLAUDE.md` + skills model — that's what makes Claude *know* you. workspace-kit is designed around it.
- **Yours, not a template.** A generic setup is a failed setup. Everything is drawn from your real answers and your real context, in your own words.
- **Teach, don't just do.** It explains what it's building and why as it goes, so you understand the system you end up owning — not a black box.
- **Plain text you own.** No hidden database, no lock-in. Everything is readable markdown files on your machine. Open any of them, change any of them, anytime.

---

Built by [ACED](https://aced.ke).
