"""Read-only checks for a UTF-8 SubRip track and optional edit boundaries."""

import argparse
import csv
import re
import sys
from fractions import Fraction
from pathlib import Path


def milliseconds(value):
    match = re.fullmatch(r"(\d{2,}):([0-5]\d):([0-5]\d),(\d{3})", value)
    if not match:
        raise ValueError(f"invalid SRT time {value!r} (expected HH:MM:SS,mmm)")
    h, m, s, ms = map(int, match.groups())
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def read_scenes(path, fps):
    """Convert half-open frame ranges to the nearest millisecond once."""
    scenes = []
    previous_end = 0
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not {"start_frame", "end_frame_exclusive"} <= set(reader.fieldnames or []):
            raise ValueError("CSV needs start_frame and end_frame_exclusive")
        for row in reader:
            start = int(row["start_frame"] or "")
            end = int(row["end_frame_exclusive"] or "")
            if not previous_end <= start < end:
                raise ValueError(f"invalid scene range on CSV line {reader.line_num}")
            scenes.append((round(start * 1000 / fps), round(end * 1000 / fps)))
            previous_end = end
    if not scenes:
        raise ValueError("empty scene list")
    return scenes


def check(path, scenes):
    raw = path.read_text(encoding="utf-8-sig").strip()
    if not raw:
        raise ValueError("empty subtitle file")
    blocks = re.split(r"\n(?:[ \t]*\n)+", raw)
    errors = []
    previous_end = 0
    for number, block in enumerate(blocks, 1):
        lines = block.splitlines()
        if len(lines) < 3 or not any(line.strip() for line in lines[2:]):
            raise ValueError(f"cue {number}: missing number, timing or text")
        if any(re.match(r"^\s*\d+:\d+:\d+[,.]\d+\s*-->", line) for line in lines[2:]):
            raise ValueError(f"cue {number}: second timing line, check for a missing blank line")
        if lines[0].strip() != str(number):
            errors.append(f"cue {number}: found index {lines[0]!r}")
        try:
            start, end = map(milliseconds, re.split(r"\s*-->\s*", lines[1].strip()))
        except ValueError as exc:
            raise ValueError(f"cue {number}: {exc}") from exc
        if end <= start:
            errors.append(f"cue {number}: non-positive duration")
        if start < previous_end:
            errors.append(f"cue {number}: overlap or out of order")
        if scenes and not any(a <= start < end <= b for a, b in scenes):
            errors.append(f"cue {number}: outside one scene ({lines[1]})")
        previous_end = max(previous_end, end)
    for error in errors:
        print(error, file=sys.stderr)
    print(f"{len(blocks)} cues, {len(scenes)} scene ranges, {len(errors)} issues")
    return int(bool(errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("srt", type=Path)
    parser.add_argument("--scenes", type=Path, help="CSV of non-overlapping scene ranges")
    parser.add_argument("--fps", help="exact timeline rate, e.g. 60 or 60000/1001")
    args = parser.parse_args()
    if bool(args.scenes) != (args.fps is not None):
        parser.error("supply --scenes and positive --fps together")
    try:
        fps = Fraction(args.fps) if args.scenes else None
        if fps is not None and fps <= 0:
            parser.error("--fps must be positive")
        scenes = read_scenes(args.scenes, fps) if args.scenes else []
        return check(args.srt, scenes)
    except (OSError, ValueError, ZeroDivisionError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
