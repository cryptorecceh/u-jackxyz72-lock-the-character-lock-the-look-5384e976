#!/usr/bin/env python3
"""ANCHOR-7: a reusable AI-video formula that locks one character.

The program writes a single formula of exactly 1,000 characters to
entry.txt. The formula names its system and its rejection rule in the
first line, then covers, in numbered steps, the character sheet and
identity anchors, a shot-prompt template, continuity locks, sound and
lip-sync, quality control and export, and a troubleshooting checklist.
Every step carries a number, a default or a checkable threshold so a
first-time creator can run it without guessing.

Pure Python standard library. The output directory is taken from
MAKEFUN_OUTPUT_DIR when set, else /output when it exists and is
writable, else the current directory. No trailing newline is written:
the gate counts characters, and the formula is exactly at the cap.
`--check` validates the formula against the gate and the brief
without writing anything.
"""

import os
import sys

FORMULA_LINES = (
    "ANCHOR-7: never prompt from memory-reuse 7 anchors/shot or reject",
    "1 SHEET Tala,5-heads:round face,amber eyes,3 freckles under L eye,"
    "copper bob+teal L streak,mustard coat,teal scarf,red boots "
    "(#E8A33D/#0F766E/#B91C1C). 9 views:front/3-4/profile/back,"
    "neutral/smile/shock,walk/point;crop face+body.",
    "2 SHOT [Tala+anchors]+[1 action/5s]+[wide/med/close,35mm,push-in]"
    "+[window light,2D gouache,thick outline];NEG no redesign/extra "
    "fingers/text/watermark/outfit change.",
    "3 LOCK seed7107,char-ref.85,style.35;LoRA/adapter if supported:"
    "24 crops,TALA7,w.8. Keep coat/scarf/boots,chipped mug,kitchen;"
    "end=next start,cut on action,6f dissolve.",
    "4 SOUND 1 voice clone:alto,145wpm;max12 words/5s,.3s pauses;"
    "voice first,lip-sync to it,mouth shut in pauses;ambience-28dB,"
    "music-18dB under speech,SFX on hits,-14LUFS.",
    "5 QC reject if >1 anchor drifts;inpaint face/hands,deflicker,"
    "12>24fps,2x upscale last;1080x1920 H.264 CRF18 AAC192k.",
    "FIX drift:ref.9,less motion|flicker:lock seed|bad lips:shorten,"
    "resync|mush:upscale last",
)

FORMULA = "\n".join(FORMULA_LINES)

# One marker per area the brief requires, checked by --check.
REQUIRED_MARKERS = (
    "ANCHOR-7",        # named system, decisive first line
    "SHEET",           # character reference sheet
    "freckles",        # identity anchors: face
    "copper bob",      # hair
    "mustard coat",    # outfit
    "#E8A33D",         # palette
    "5-heads",         # proportions
    "SHOT",            # scene/shot prompt template
    "35mm",            # camera
    "window light",    # lighting
    "2D gouache",      # style
    "NEG",             # negative prompt
    "seed7107",        # continuity: seed
    "char-ref.85",     # reference images with weight
    "LoRA/adapter",    # adapter where supported
    "chipped mug",     # prop consistency
    "kitchen",         # background consistency
    "cut on action",   # multi-shot transition
    "voice clone",     # voice profile
    "145wpm",          # dialogue timing
    "lip-sync",        # lip-sync
    "ambience-28dB",   # ambience
    "music-18dB",      # music level
    "SFX on hits",     # SFX cued to action
    "deflicker",       # flicker fix
    "12>24fps",        # frame interpolation
    "2x upscale",      # upscale
    "H.264 CRF18",     # export settings
    "FIX drift",       # troubleshooting checklist
)

MAX_CHARS = 1000

# The seven identity anchors the first line promises to reuse.
ANCHORS = (
    "round face",
    "amber eyes",
    "3 freckles",
    "copper bob",
    "teal L streak",
    "mustard coat",
    "red boots",
)


def check(text):
    """Return gate/brief problems with text; empty list means valid."""
    problems = []
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append("length %d outside 1-%d" % (len(text), MAX_CHARS))
    if not text.strip():
        problems.append("only whitespace")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            problems.append("brief marker missing: " + marker)
    for anchor in ANCHORS:
        if anchor not in text:
            problems.append("identity anchor missing: " + anchor)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not encodable as UTF-8")
    return problems


def output_dir():
    """Where entry.txt belongs: env override, /output, else cwd."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.getcwd()


def main(argv):
    if argv == ["--check"]:
        problems = check(FORMULA)
        if problems:
            print("FAIL:", "; ".join(problems))
            return 1
        print("OK %d chars, %d brief markers" % (len(FORMULA),
                                                 len(REQUIRED_MARKERS)))
        return 0
    if argv:
        print("usage: main.py [--check]", file=sys.stderr)
        return 2
    problems = check(FORMULA)
    if problems:
        print("FAIL:", "; ".join(problems), file=sys.stderr)
        return 1
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(FORMULA)
    print("wrote %s (%d chars)" % (path, len(FORMULA)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
