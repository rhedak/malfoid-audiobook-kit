#!/usr/bin/env python3
"""Estimate when each chapter image should switch in, from where it sits in the text.

The chapter's wording is laid out across the MP3 in proportion to its length, so an image
placed after a given sentence switches at roughly that share of the spoken time.
Expect an error of a few seconds. Check the first render.

Usage:
    python tools/estimate_switches.py stories/<story>/chapters/ch02_x.md anchors.json \
        --audio stories/<story>/audiobook/ch02_x.mp3 [--text-start 17.21] [--skip-first]

anchors.json: a list, in story order:
    [{"image": "images/chapter02/image01.png", "after": "a short phrase from the paragraph"},
     {"image": "images/chapter02/image02.png", "before": "a short phrase that starts the paragraph"}]
"after" switches just past the end of that phrase; "before" switches at its start.
Use short, distinctive phrases copied from the chapter .md file (not long excerpts).

Prints JSON ready to paste into the "switches" list of a video config.
Options:
    --text-start  seconds into the MP3 where the chapter text begins (after any jingles or
                  spoken heading). Default 0.
    --text-end    seconds where the text ends. Default: the MP3 length.
    --skip-first  leave out the first planned line (the spoken chapter heading).
Needs the audiobook_tts package for the text planner. Its src folder comes from
AUDIOBOOK_TTS_SRC, or else from a sibling checkout: <parent of this repo>/audiobook_tts/src.
Each anchor phrase must occur exactly once in the chapter text; otherwise the script stops.
"""
import argparse
import json
import os
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SRC = os.environ.get("AUDIOBOOK_TTS_SRC") or str(REPO.parent / "audiobook_tts" / "src")


def spoken_text(md_path: Path, skip_first: bool) -> str:
    sys.path.insert(0, SRC)
    from audiobook_tts.build import plan_utterances  # noqa: E402

    lines = [getattr(u, "text", u) for u in plan_utterances(md_path.read_text())]
    if skip_first:
        lines = lines[1:]
    return " ".join(lines)


def audio_seconds(mp3: Path) -> float:
    from pydub import AudioSegment

    return len(AudioSegment.from_mp3(str(mp3))) / 1000


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("chapter", type=Path)
    ap.add_argument("anchors", type=Path)
    ap.add_argument("--audio", type=Path, required=True)
    ap.add_argument("--text-start", type=float, default=0.0)
    ap.add_argument("--text-end", type=float, default=None)
    ap.add_argument("--skip-first", action="store_true")
    args = ap.parse_args()

    full = spoken_text(args.chapter, args.skip_first)
    total = len(full)
    end = args.text_end if args.text_end is not None else audio_seconds(args.audio)
    span = end - args.text_start

    switches = []
    for item in json.loads(args.anchors.read_text()):
        phrase = item.get("after") or item.get("before")
        hits = full.count(phrase)
        if hits == 0:
            sys.exit(f"phrase not found in chapter text: {phrase!r}")
        if hits > 1:
            sys.exit(f"phrase occurs {hits} times, use a more distinctive one: {phrase!r}")
        pos = full.find(phrase)
        if "after" in item:
            pos += len(phrase)
        at = args.text_start + span * pos / total
        switches.append({"at": round(at, 1), "image": item["image"]})
        print(f"{item['image']}: {at:.1f} s", file=sys.stderr)

    print(json.dumps(switches, indent=2))


if __name__ == "__main__":
    main()
