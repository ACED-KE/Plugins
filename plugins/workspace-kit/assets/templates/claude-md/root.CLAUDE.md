<!--
  workspace-kit template — root.CLAUDE.md
  This is a TEMPLATE the installer stamps into the very top of the user's workspace,
  saved there as plain `CLAUDE.md`. Claude reads this file automatically every time it
  opens this workspace — it's the first thing it sees, so it's how Claude "knows" who
  you are and how your world is laid out.

  The installer fills every <PLACEHOLDER> with real answers from the setup conversation
  and DELETES the parts that don't apply (e.g. the whole Team block for a solo user).
  Strip this comment and all the other authoring-note comments before saving.

  AUTHORING RULES (keep this file honest):
  • This is the ROUTER, not the warehouse. It loads into every single session, so every
    line is a permanent cost. Keep it lean — aim under ~150 lines.
  • Every line must either ACT (a fact/rule Claude follows) or POINT ("each area has its
    own CLAUDE.md — read it there"). No table-of-contents of the whole workspace.
  • Be specific, never vague. "We sell fractional CFO services to Series-A startups"
    beats "we help businesses grow."
  • Push detail DOWN to where the work lives — each area's own CLAUDE.md, and depth notes
    under resources/memory/. The root only carries whole-you / whole-org context.
  • No contradictions across levels. If an area's CLAUDE.md says one thing, this can't say
    the opposite.
-->

# <WORKSPACE NAME — e.g. "Acme Studio Workspace" or "Sam's Workspace">

<ONE LINE: whose workspace this is and what it's for. e.g. "The working home for everything Acme Studio does — client projects, our own marketing, and operations." For a solo user: "Maria's workspace — consulting work, content, and the back-office that keeps it running.">

<!--
  OPTIONAL personal-voice import. Only include this block if the user chose to capture a
  small "how I work" note in setup. The @path syntax pulls that file into context
  automatically every session — so Claude picks up your working style without you pasting
  it each time. Keep how-i-work.md SHORT: voice, a few do's/don'ts, how you like things
  presented. It is NOT the centerpiece.

  MUST DELETE if the user skipped the "how I work" note: remove this whole block — the
  ## How I work heading AND the @docs/how-i-work.md line below. Leaving the line in points
  an @import at a file that was never created, and Claude tries (and fails) to resolve it
  every single session. If how-i-work.md does not exist, this line cannot remain.
-->
## How I work
@docs/how-i-work.md

## Who we are
<!--
  The heart of the file. This is the context that makes Claude "know" your world. Fill it
  with what you'd tell a sharp new hire on day one. Solo or org, you still need this —
  just write it as "I/my" for solo and "we/our" for a team.

  Replace the bracketed lines with real, specific content. Cut any line that doesn't apply.
-->
- **What we do:** <plain description of the business / your work — who you serve and what you deliver. Be concrete.>
- **Who we serve:** <your clients / audience / market — the kind of people the work is for.>
- **How we sound:** <your voice in one or two lines — e.g. "direct, warm, no corporate filler" or "polished and precise for finance clients.">
- **Do:** <the few things that always matter — e.g. "always double-check numbers against the source," "keep client names out of anything public.">
- **Don't:** <the few hard lines — e.g. "never send anything to a client without showing me first," "never mix one client's data into another's folder.">

<!--
  TEAM BLOCK — include ONLY for an org/team. DELETE this entire section for a solo user.
  A roster gives Claude the people and roles behind the work, so it knows who owns what
  and who to attribute things to. The "Account note" line matters when several people
  share one login — it tells Claude how to tell sessions/work apart.
-->
## The team
<!-- One row per person: name — role — what they own. Keep it to the people Claude will
     actually need to reason about. -->
| Person | Role | Owns |
|--------|------|------|
| <Name> | <Role> | <area(s) / responsibility> |
| <Name> | <Role> | <area(s) / responsibility> |

<!-- Account note — include if the team shares a single Claude/computer login. e.g.
     "We share one account; sessions are tagged with the person's name in the task file
     so work doesn't get crossed." Delete if everyone has their own login. -->
<ACCOUNT NOTE — or delete>

## Workspace map
<!--
  How this workspace is laid out, so Claude knows where things live and where new work
  goes. This stays nearly identical across workspaces — it mirrors the PARA model the
  installer built. Adjust the bucket descriptions to name a couple of the user's REAL
  areas/projects so it's concrete, but keep the four buckets.
-->
Organized with **PARA** — four buckets, ordered by how active they are:

- `1-projects/` — time-bound work with a finish line (e.g. <a real project of theirs>). When it ships, the whole folder moves to `4-archive/`.
- `2-areas/` — ongoing responsibilities with no end date (e.g. <a real area of theirs>).
- `3-resources/` — reference material that isn't tied to one project.
- `4-archive/` — retired projects and areas, kept for reference but out of the way.

Inside every project and area: `tasks/` (one folder per task, anchored by a file named `<Task Name> - task.md`), `tasks/completed/` for finished tasks, and `resources/` for reference specific to that work.

**Each area and project has its own `CLAUDE.md`** — deeper context that loads only when you're working there. When you open one, read it; this root file stays high-level on purpose.

Custom skills (your repeatable abilities) live in `.claude/skills/`. The ones set up for you: `tracking-work` (keeps every task's notes current), `maintaining-conventions` (keeps these CLAUDE.md files current as things change), and `tidying-workspace` (the nightly tidy-up). The `2-areas/ai-workflow-center/` area is the manual for this whole system — start there if you ever want to understand or extend it.
