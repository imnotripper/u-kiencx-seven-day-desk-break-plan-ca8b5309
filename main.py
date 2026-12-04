"""Seven-Day Desk-Break Plan.

One routine a day, five minutes or less, no equipment. The plan
covers all four required elements across the week: neck and
shoulders (Mon, Wed, Sat), eye rest (Tue), breathing (Thu),
wrists (Fri), and a walk that ties it together (Sun). Safety is
first by design: every movement is slow and gentle, the neck
work says plainly to stop if it hurts, and nothing jerks, cracks
or loads a joint. Each day names exact counts and holds so a
beginner can follow it cold.
"""

import os
import sys

ENTRY_TEXT = (
    "Mon \u2014 Neck release: chin to chest, hold 15 seconds; ear to each "
    "shoulder, 10 seconds each. Slow only, stop if it hurts.\n"
    "Tue \u2014 Eye rest: close your eyes for 30 seconds, then look 20 feet "
    "away for 20 seconds and blink slowly 10 times. Repeat 5 times.\n"
    "Wed \u2014 Shoulder rolls: 10 slow backward rolls, 10 forward, then "
    "squeeze shoulder blades together and hold 5 seconds, 5 times.\n"
    "Thu \u2014 Box breathing: in 4, hold 4, out 4, hold 4, for 4 minutes. "
    "Drop your shoulders on every exhale.\n"
    "Fri \u2014 Wrist care: arm straight, palm down, gently pull fingers "
    "back with the other hand, 15 seconds each side (stop if it pinches); "
    "then 10 wrist circles each way.\n"
    "Sat \u2014 Stand tall: stand, feet hip-width, reach arms overhead, "
    "lean gently left then right, 10 seconds each; finish with a slow "
    "spinal twist each way.\n"
    "Sun \u2014 Walk + breathe: 5-minute walk around the office or home, "
    "breathing in for 4 steps and out for 6. Done."
)

MAX_CHARS = 1000


def validate(text):
    """Enforce the competition gates; fail loudly on any violation."""
    if not text or not text.strip():
        raise SystemExit("entry text must not be blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise SystemExit(
            "entry text must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
    return text


def output_dir():
    """Resolve the output directory from the environment."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    text = validate(ENTRY_TEXT)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.replace(tmp, target)
    print("wrote %s (%d chars, %d words)" % (target, len(text), len(text.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
