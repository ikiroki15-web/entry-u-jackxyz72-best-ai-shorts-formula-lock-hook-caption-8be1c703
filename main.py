"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Builds one compact, repeatable formula for 30-second faceless AI Shorts
and writes it to /output/entry.txt.

The gate only accepts UTF-8 text of 1..280 characters, so the formula is
assembled from five tight sections and checked against that cap before
anything is written:

  HOOK    -- the exact first-two-seconds template (opening frame, first
             spoken line, open loop it plants).
  CAPS    -- the caption system (word-by-word, font, placement, which
             words get highlighted and why).
  BEATS   -- the second-by-second retention map for the example Short
             "I Let My AI Farm a Testnet While I Slept", with the re-hook
             and the payoff ending that loops into tomorrow.
  TOOLS   -- the tool chain and exact settings to rerun it tomorrow.
  SERIES  -- how the three locks carry from one Short to the next.

Usage: python3 main.py  (writes /output/entry.txt; set OUTPUT_PATH to
override the destination for a local playtest run)
"""

import os
import sys


# --- The formula, as data -------------------------------------------------
#
# Keeping every section as data (not one pasted blob) makes the formula
# auditable beat by beat and lets the length guard below prove the gate
# before the file is written.

HOOK = {
    "window": "0-2s",
    "frame": "alarm 06:00",
    "line": "'My AI earned overnight'",
    "loop": "kept?",
}

CAPTIONS = {
    "mode": "word-by-word",
    "font": "Anton Bold",
    "colour": "white/yellow $/time",
    "place": "low",
}

# Retention beats for the example Short, in seconds. Each tuple is
# (start, end, what happens on screen / in the voiceover).
BEATS = [
    (0, 2, "hook"),
    (2, 6, "bal"),
    (6, 18, "re-hook 02:00/03:30/05:00"),
    (18, 24, "fail"),
    (24, 30, "now+'sell?'"),
]

TOOLS = {
    "script": "GPT",
    "voice": "11Labs",
    "cut": "CapCut",
    "canvas": "1080x1920",
    "fps": "30fps",
}

SERIES = "same alarm, new Q daily"

GATE_MIN = 1
GATE_MAX = 280


def render_hook(hook):
    return (
        "HOOK {window}: {frame} {line}; loop: {loop}".format(**hook)
    )


def render_captions(caps):
    return (
        "CAPS: {mode}, {font}, {colour} {place}.".format(**caps)
    )


def render_beats(beats):
    spans = ", ".join(
        "{start}-{end} {label}".format(start=s, end=e, label=label)
        for (s, e, label) in beats
    )
    return "BEATS: " + spans


def render_tools(tools):
    chain = "{script}/{voice}/{cut}".format(**tools)
    return "TOOLS: {chain} {canvas} {fps}.".format(
        chain=chain, canvas=tools["canvas"], fps=tools["fps"]
    )


def render_series(rule):
    return "SERIES: " + rule


def build_entry():
    sections = [
        render_hook(HOOK),
        render_captions(CAPTIONS),
        render_beats(BEATS),
        render_tools(TOOLS),
        render_series(SERIES),
    ]
    return " ".join(sections)


def main():
    entry = build_entry()

    # The gate: /output/entry.txt must be UTF-8 text of 1..280 characters,
    # not only whitespace. Fail loudly here instead of shipping an entry
    # the scorer would refuse.
    if not (GATE_MIN <= len(entry) <= GATE_MAX):
        print(
            "entry is {n} chars, outside the {lo}..{hi} gate".format(
                n=len(entry), lo=GATE_MIN, hi=GATE_MAX
            ),
            file=sys.stderr,
        )
        return 1
    if not entry.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    dest = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)

    print("wrote {n} chars to {dest}".format(n=len(entry), dest=dest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
