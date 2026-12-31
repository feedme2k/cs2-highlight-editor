"""Compare the featured players with the actual card inputs and optional review frames."""

import argparse
import csv
import subprocess
import sys
from pathlib import Path


def rows(path, fields):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        header = reader.fieldnames or []
        if len(set(header)) != len(header) or not set(fields) <= set(header):
            raise ValueError(f"{path}: expected unique columns including {', '.join(fields)}")
        for row in reader:
            if None in row or None in row.values() or not row["player"].strip():
                raise ValueError(f"{path}:{reader.line_num}: malformed row or blank player")
            yield {key: row[key].strip() for key in fields}


def check(roster, cards):
    from PIL import Image

    expected = {r["player"] for r in rows(roster, ["player"])}
    if not expected:
        raise ValueError("empty roster")
    seen, frames, issues = set(), {}, []
    for row in rows(cards, ["player", "avatar", "frame"]):
        player = row["player"]
        if player in seen:
            issues.append(f"{player}: duplicate introduction")
        seen.add(player)
        frame = int(row["frame"])
        if frame < 0:
            raise ValueError(f"{player}: negative frame")
        frames.setdefault(frame, []).append(player)
        if not row["avatar"]:
            issues.append(f"{player}: missing avatar, check for a fallback")
            continue
        path = cards.parent / row["avatar"]
        if not path.is_file():
            issues.append(f"{player}: missing file {path}")
            continue
        try:
            with Image.open(path) as image:
                image.load()
                if image.convert("RGBA").getchannel("A").getbbox() is None:
                    issues.append(f"{player}: fully transparent avatar")
        except (OSError, ValueError, Image.DecompressionBombError) as error:
            issues.append(f"{player}: cannot decode avatar ({error})")
    issues.extend(f"{p}: missing card" for p in sorted(expected - seen))
    issues.extend(f"{p}: unexpected card" for p in sorted(seen - expected))
    return frames, issues


def export_frames(video, folder, frames):
    """Decode by display index, even for a missing portrait. Never overwrite an earlier proof."""
    video = video.resolve(strict=True)
    if not video.is_file():
        raise ValueError("expected a local video file")
    folder.mkdir()
    select = "+".join(f"eq(n\\,{n})" for n in sorted(frames))
    subprocess.run([
        "ffmpeg", "-nostdin", "-v", "error", "-xerror", "-n", "-i", str(video),
        "-map", "0:V:0", "-vf", "select=" + select, "-fps_mode", "passthrough",
        "-frames:v", str(len(frames)), "-start_number", "1", "%03d.png",
    ], check=True, cwd=folder)
    for index, frame in enumerate(sorted(frames), 1):
        path = folder / f"{index:03d}.png"
        if not path.is_file():
            raise ValueError(f"frame {frame} not decoded, check the video and frame range")
        print(f"{path}  frame {frame}  {', '.join(frames[frame])}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roster", type=Path, help="CSV with player, repeats allowed")
    parser.add_argument("cards", type=Path, help="CSV with player,avatar,frame (zero-based)")
    parser.add_argument("--video", type=Path, help="local film or frame-matched proxy")
    parser.add_argument("--frames-dir", type=Path, help="new directory for PNG review frames")
    args = parser.parse_args()
    if bool(args.video) != bool(args.frames_dir):
        parser.error("use --video and --frames-dir together")
    try:
        frames, issues = check(args.roster, args.cards)
        for issue in issues:
            print(issue, file=sys.stderr)
        if args.video and frames:
            export_frames(args.video, args.frames_dir, frames)
    except (ImportError, OSError, ValueError, csv.Error, subprocess.CalledProcessError) as error:
        print(error, file=sys.stderr)
        return 2
    print(f"Cards: {sum(map(len, frames.values()))}. Issues: {len(issues)}. Verify portraits visually.")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
