#!/usr/bin/env python3
"""
extract-transcript.py — turn a raw Claude Code session file into a readable note.

Claude Code quietly saves every conversation as a raw .jsonl file (one JSON
object per line) under ~/.claude/projects/<encoded-project>/<session-uuid>.jsonl.
Those files are not meant to be read by a human. This script reads one of them
and prints a clean Markdown transcript: each turn labelled (You / Claude), in
order, with timestamps, and the tool-call noise summarised down to one line
instead of dumped in full.

USAGE
    python3 extract-transcript.py <path-to-session.jsonl> [output.md]

  - With one argument, the Markdown is printed to the screen (stdout), so you
    can pipe or redirect it wherever you like:
        python3 extract-transcript.py ~/.claude/projects/-/abc123.jsonl > note.md
  - With a second argument, it is written straight to that file instead:
        python3 extract-transcript.py ~/.claude/projects/-/abc123.jsonl note.md

Pure Python 3 standard library — nothing to install. Malformed or partial lines
are skipped quietly rather than crashing, so a half-written live session still
produces a usable transcript.
"""

import json
import sys
from datetime import datetime, timezone

# -----------------------------------------------------------------------------
# Helpers
# -----------------------------------------------------------------------------

# How long a single tool result / tool input may be before we trim it. We keep
# transcripts readable, not exhaustive — the raw file is always there for detail.
MAX_RESULT_CHARS = 600


def parse_lines(path):
    """Yield one parsed JSON object per non-blank line, skipping anything that
    won't parse (partial final line of a live session, stray blank line, etc.)."""
    try:
        f = open(path, "r", encoding="utf-8")
    except OSError as e:
        sys.stderr.write(f"Could not open {path}: {e}\n")
        sys.exit(1)
    with f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except (json.JSONDecodeError, ValueError):
                # A malformed or half-written line — skip it, don't crash.
                continue


def fmt_time(ts):
    """Turn an ISO timestamp into a short local 'YYYY-MM-DD HH:MM' string.
    Returns '' if there's no usable timestamp."""
    if not ts:
        return ""
    try:
        # Stored timestamps look like '2026-06-10T15:43:02.246Z'.
        dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
        dt = dt.astimezone()  # show in the machine's local time
        return dt.strftime("%Y-%m-%d %H:%M")
    except (ValueError, AttributeError):
        return ts


def clean_command(text):
    """Slash-command turns arrive wrapped in <command-name>/<command-args> tags
    (and sometimes a long boilerplate caveat). Render them as a plain command
    line instead of leaking the XML, and drop the caveat noise entirely."""
    if "<command-name>" in text or "<command-message>" in text or "<command-args>" in text:
        name = _between(text, "<command-name>", "</command-name>")
        args = _between(text, "<command-args>", "</command-args>")
        stdout = _between(text, "<local-command-stdout>", "</local-command-stdout>")
        if name:
            line = name.strip()
            if args and args.strip():
                line += " " + args.strip()
            if stdout and stdout.strip():
                line += f"\n\n```\n{stdout.strip()}\n```"
            return line
        return ""  # malformed command block with no name — nothing to show
    # A standalone command-output / caveat block (arrives as its own entry) —
    # show the output plainly, drop the boilerplate caveat.
    if "<local-command-stdout>" in text:
        out = _between(text, "<local-command-stdout>", "</local-command-stdout>").strip()
        return f"```\n{out}\n```" if out else ""
    if "<local-command-caveat>" in text:
        return ""
    return text


def _between(text, start, end):
    i = text.find(start)
    if i == -1:
        return ""
    i += len(start)
    j = text.find(end, i)
    if j == -1:
        return ""
    return text[i:j]


def truncate(text, limit=MAX_RESULT_CHARS):
    text = text.strip()
    if len(text) <= limit:
        return text
    return text[:limit].rstrip() + f"  … [trimmed, {len(text)} chars total]"


# -----------------------------------------------------------------------------
# Content extraction
# -----------------------------------------------------------------------------

def render_user(message):
    """Return the human-readable text of a user turn, or None if this 'user'
    entry is really just a tool result being fed back to Claude (noise)."""
    content = message.get("content")

    if isinstance(content, str):
        return clean_command(content).strip() or None

    if isinstance(content, list):
        # If every block is a tool_result, this is machinery, not a person.
        block_types = [b.get("type") for b in content if isinstance(b, dict)]
        if block_types and all(t == "tool_result" for t in block_types):
            return None

        parts = []
        for b in content:
            if not isinstance(b, dict):
                continue
            bt = b.get("type")
            if bt == "text":
                txt = clean_command(b.get("text", "")).strip()
                if txt:
                    parts.append(txt)
            elif bt == "image":
                parts.append("_[image attached]_")
            # tool_result blocks mixed in with real text are dropped silently.
        return "\n\n".join(parts).strip() or None

    return None


def render_assistant(message):
    """Return (text, tool_lines) for an assistant turn.
    text       = what Claude actually said (text blocks joined)
    tool_lines = one short bullet per tool it called, e.g. '🔧 Read(file_path=…)'
    Thinking blocks are omitted — they're internal, not part of the record."""
    content = message.get("content")
    text_parts = []
    tool_lines = []

    if isinstance(content, str):
        return content.strip(), []

    if isinstance(content, list):
        for b in content:
            if not isinstance(b, dict):
                continue
            bt = b.get("type")
            if bt == "text":
                t = b.get("text", "").strip()
                if t:
                    text_parts.append(t)
            elif bt == "tool_use":
                tool_lines.append(_summarise_tool_use(b))
            # 'thinking' / 'redacted_thinking' deliberately skipped.

    return "\n\n".join(text_parts).strip(), tool_lines


def _summarise_tool_use(block):
    """One-line summary of a tool call: name + a hint of its key argument."""
    name = block.get("name", "tool")
    inp = block.get("input", {})
    hint = ""
    if isinstance(inp, dict):
        # Show the most identifying argument if we recognise one.
        for key in ("file_path", "path", "command", "pattern", "query", "url", "description"):
            if key in inp and inp[key]:
                val = str(inp[key]).replace("\n", " ")
                hint = f"{key}={truncate(val, 100)}"
                break
    return f"🔧 {name}({hint})" if hint else f"🔧 {name}"


# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------

def build_markdown(path):
    objects = list(parse_lines(path))

    # Pull a session id and the first/last timestamps for a small header.
    session_id = ""
    cwd = ""
    timestamps = []
    for o in objects:
        if not session_id:
            session_id = o.get("sessionId", "")
        if not cwd and o.get("cwd"):
            cwd = o.get("cwd")
        if o.get("timestamp"):
            timestamps.append(o["timestamp"])

    lines = []
    lines.append("# Session Transcript")
    lines.append("")
    if session_id:
        lines.append(f"**Session:** `{session_id}`  ")
    if cwd:
        lines.append(f"**Working directory:** `{cwd}`  ")
    if timestamps:
        start = fmt_time(timestamps[0])
        end = fmt_time(timestamps[-1])
        span = start if start == end else f"{start} → {end}"
        lines.append(f"**When:** {span}  ")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Claude Code writes each piece of a single turn (a sentence, then a tool
    # call, then another sentence) as its OWN line in the raw file. Reading them
    # one-header-per-line is exhausting, so we group consecutive lines from the
    # same speaker into one block — the way the conversation actually flowed.
    turn_count = 0
    cur_role = None        # 'user' or 'assistant'
    cur_ts = ""            # timestamp of the first line in the current block
    cur_chunks = []        # the rendered pieces of the current block

    def flush():
        nonlocal turn_count
        if not cur_chunks:
            return
        if cur_role == "user":
            header = f"### 🧑 You — {cur_ts}" if cur_ts else "### 🧑 You"
        else:
            header = f"### 🤖 Claude — {cur_ts}" if cur_ts else "### 🤖 Claude"
        lines.append(header)
        lines.append("")
        lines.append("\n\n".join(cur_chunks).strip())
        lines.append("")
        turn_count += 1

    for o in objects:
        otype = o.get("type")
        # Only real conversation turns. Everything else (mode, queue-operation,
        # attachment, last-prompt, system, meta) is machinery — skip it.
        if otype not in ("user", "assistant"):
            continue
        if o.get("isMeta"):
            continue

        message = o.get("message", {})
        if not isinstance(message, dict):
            continue

        ts = fmt_time(o.get("timestamp"))

        if otype == "user":
            piece = render_user(message)
        else:
            text, tool_lines = render_assistant(message)
            bits = []
            if text:
                bits.append(text)
            if tool_lines:
                bits.append("\n".join(f"- {tl}" for tl in tool_lines))
            piece = "\n\n".join(bits) if bits else None

        if not piece:
            continue

        # Same speaker continuing? Append to the open block. Otherwise close the
        # old block and start a new one.
        if otype == cur_role:
            cur_chunks.append(piece)
        else:
            flush()
            cur_role = otype
            cur_ts = ts
            cur_chunks = [piece]

    flush()

    if turn_count == 0:
        lines.append("_(No conversation turns found in this session.)_")
        lines.append("")

    return "\n".join(lines)


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        sys.stderr.write(
            "Usage: python3 extract-transcript.py <session.jsonl> [output.md]\n"
        )
        sys.exit(0 if args else 1)

    in_path = args[0]
    out_path = args[1] if len(args) > 1 else None

    markdown = build_markdown(in_path)

    if out_path:
        try:
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(markdown)
                if not markdown.endswith("\n"):
                    f.write("\n")
        except OSError as e:
            sys.stderr.write(f"Could not write {out_path}: {e}\n")
            sys.exit(1)
    else:
        sys.stdout.write(markdown)
        if not markdown.endswith("\n"):
            sys.stdout.write("\n")


if __name__ == "__main__":
    main()
