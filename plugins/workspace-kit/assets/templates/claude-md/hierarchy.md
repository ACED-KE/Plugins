# How your CLAUDE.md files fit together

A plain-English guide to the three templates in this folder — what each one is, and the
one idea (`@`-imports) that ties them together. You don't need to be technical to get this.
Read it once and the whole "memory" part of your workspace makes sense.

## The one big idea: CLAUDE.md is memory

Claude starts every conversation with a blank slate — it doesn't remember your last chat.
A **CLAUDE.md** file fixes that. It's just a notes file written in plain text, but it's
special: **Claude reads it automatically, every time, the moment it opens that folder.**
You never have to paste it or remind Claude it's there.

So a CLAUDE.md is how you *teach Claude something once* and have it remembered forever.
Put your company's story in one, and from then on Claude knows your company. Put a client's
quirks in another, and Claude knows them whenever it works on that client.

## The three levels (they nest)

You don't put everything in one giant file. You spread it across levels, like a building
with floors — and Claude automatically reads the floors that apply to where it's standing.

```
your-workspace/
├── CLAUDE.md                          ← ROOT: the whole you / the whole company
│
├── 2-areas/
│   └── marketing/
│       ├── CLAUDE.md                  ← AREA: just how marketing works
│       └── newsletter/
│           └── CLAUDE.md              ← SUBFOLDER: just this one sub-thing
```

1. **Root `CLAUDE.md`** (`root.CLAUDE.md` here) — the top of your workspace. The big
   picture: who you are or what your company does, your voice, your team, and a map of how
   the workspace is laid out. Claude reads this in **every** session, so it's kept short
   and high-level.

2. **Area `CLAUDE.md`** (`area.CLAUDE.md` here) — one per area of responsibility or per
   project (marketing, operations, a specific client). It holds how *that* area works — its
   tools, its standards, where things stand right now. Claude reads it **only when it's
   working inside that folder**, so it can afford more detail.

3. **Subfolder `CLAUDE.md`** (`subfolder.CLAUDE.md` here) — an optional, even deeper note
   for a specific sub-thing inside an area (one big client, one product). Most folders
   don't need one. Use it only when a sub-scope has its own quirks worth remembering.

**The payoff:** when Claude opens your newsletter folder, it automatically has the root
file *and* the marketing file *and* the newsletter file — all stacked, all in mind at once.
The closer it gets to the work, the more specific its memory becomes. You never manage any
of this; it just happens.

## The `@`-import trick

Inside the root file you'll sometimes see a line like:

```
@docs/how-i-work.md
```

That single line means **"also pull in that other file here, automatically."** It's a
shortcut so you can keep a longer note (like your working style) in its own tidy file, and
have Claude load it every session without copy-pasting it into the root. Think of it as a
link that Claude actually follows and reads, not just a reference.

You'll mostly leave these alone. Just know: if you see an `@`-line and want to change what
it loads, you edit the file it points to.

## The one rule that keeps it healthy

**Keep each file lean, and push detail down to where it's used.** The root file is read
constantly, so it stays a high-level map — not a dumping ground. Deep history, the reasons
behind a decision, the thing that once went wrong — those go into depth notes
(`resources/memory/decisions.md`, `gotchas.md`, `timeline.md`) inside the relevant area,
not into the always-loaded files. A lean CLAUDE.md keeps Claude fast and focused; a bloated
one slows everything down and buries the signal.

## What about MCPs and the fancy stuff?

You may hear about "MCPs" (ways to connect Claude to outside tools). They're a nice extra,
but **none of this depends on them.** Your memory system is just these plain CLAUDE.md files
and your skills folder. That's the whole engine — and it works entirely on your own machine.

---

*These three templates are filled in for you during setup. You can always open any
CLAUDE.md, read it, and edit it by hand — it's just plain text. If Claude ever gets
something about you wrong, fix it in the CLAUDE.md and it's corrected from then on.*
