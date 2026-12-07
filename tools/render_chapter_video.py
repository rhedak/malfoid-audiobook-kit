#!/usr/bin/env python3
"""Render a chapter MP4: the chapter MP3 as sound, a still image on screen, switching at set times.

Usage:
    python tools/render_chapter_video.py stories/<story>/video/ch02.json
    python tools/render_chapter_video.py stories/<story>/video/ch02.json --duration 20   # quick test

Config (JSON). Paths are relative to the story folder (the folder above video/):
    {
      "audio":    "audiobook/ch02_the_empty_seat.mp3",
      "output":   "audiobook/_video/ch02_the_empty_seat.mp4",
      "cover":    "images/cover.jpg",
      "switches": [ {"at": 106.9, "image": "images/chapter02/image01.png"},
                    {"at": 226.4, "image": "images/chapter02/image02.png"} ]
    }
The cover is on screen from 0 s. Each switch shows its image from "at" seconds (seconds into the MP3).
Images are shown whole, centred, on a blurred copy of themselves, so portrait art fills 16:9.
Needs ffmpeg (set FFMPEG if it is not on PATH).
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def ffmpeg_bin() -> str:
    return os.environ.get("FFMPEG") or shutil.which("ffmpeg") or "/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg"


def still_chain(index: int) -> str:
    """Filter that turns still image input `index` into a 1920x1080 frame [v{index}]."""
    return (
        f"[{index}:v]split[a{index}][b{index}];"
        f"[a{index}]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=25:5[bg{index}];"
        f"[b{index}]scale=-2:1080[fg{index}];"
        f"[bg{index}][fg{index}]overlay=(W-w)/2:0[v{index}]"
    )


def build_command(story: Path, cfg: dict, duration: float | None, preset: str, crf: int) -> list[str]:
    images = [story / cfg["cover"]] + [story / s["image"] for s in cfg["switches"]]
    times = [s["at"] for s in cfg["switches"]]
    audio = story / cfg["audio"]
    out = story / cfg["output"]
    out.parent.mkdir(parents=True, exist_ok=True)

    for p in images + [audio]:
        if not p.exists():
            sys.exit(f"missing file: {p}")

    cmd = [ffmpeg_bin(), "-loglevel", "error", "-y"]
    for img in images:
        cmd += ["-loop", "1", "-i", str(img)]
    cmd += ["-i", str(audio)]

    n = len(images)
    chains = [still_chain(i) for i in range(n)]
    current = "v0"
    graph = list(chains)
    for i, t in enumerate(times, start=1):
        nxt = f"o{i}" if i < len(times) else "vout"
        graph.append(f"[{current}][v{i}]overlay=0:0:enable='gte(t,{t})'[{nxt}]")
        current = nxt
    if not times:
        graph.append("[v0]null[vout]")

    cmd += ["-filter_complex", ";".join(graph), "-map", "[vout]", "-map", f"{n}:a"]
    if duration:
        cmd += ["-t", str(duration)]
    cmd += ["-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-tune", "stillimage",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
            "-movflags", "+faststart", str(out)]
    return cmd


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config", type=Path, help="video config JSON, e.g. stories/<story>/video/ch02.json")
    ap.add_argument("--duration", type=float, default=None, help="render only this many seconds (test)")
    ap.add_argument("--preset", default="veryfast", help="x264 preset (default veryfast)")
    ap.add_argument("--crf", type=int, default=20, help="x264 quality, lower is better (default 20)")
    ap.add_argument("--dry-run", action="store_true", help="print the ffmpeg command and stop")
    args = ap.parse_args()

    cfg = json.loads(args.config.read_text())
    story = args.config.resolve().parent.parent
    cmd = build_command(story, cfg, args.duration, args.preset, args.crf)
    if args.dry_run:
        print(" ".join(f"'{c}'" if " " in c else c for c in cmd))
        return
    subprocess.run(cmd, check=True)
    print(f"wrote {story / cfg['output']}")


if __name__ == "__main__":
    main()
