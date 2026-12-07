# Method

Setup is in the main README. Run the commands from this repo; `<story>` is the path to your story folder.
The two tagging scripts come from a clone of [audiobook_tts](https://github.com/rhedak/audiobook_tts)
next to this repo.

## 1. Story folder

```
<story>/
  chapters/ch01_title.md            your prose: "# Heading", blank lines, "---" scene breaks
  speaker_tags/voices.json          one voice per speaker
  speaker_tags/ops/ch01.json        who says which line
  speaker_tags/pronunciations.json  optional respellings, e.g. {"read by": "reed by"}
  voices/                           your own locked voices (optional)
  images/                           cover and chapter art, for videos
  video/ch01.json                   video config
  audiobook/                        output
```

Copy `example/` to start.

## 2. Cast the voices

Listen to `voices/samples/` and pick one per speaker. `Narrator` is required.
Paths in `voices.json` are relative to the story folder, so copy the chosen `.pt` files into
`<story>/voices/` and write `voices/<Name>.pt`.

To design a new voice instead, write candidates to `speaker_tags/candidates.json`:

```json
{"engine": "omnivoice",
 "candidates": {"captain_A": {"design": "male, middle-aged, low pitch, british accent", "seed": 1234}}}
```

Make the clips, listen, put the winning design and seed in `voices.json`, then lock it:

```bash
uv run audiobook-build <story> --samples
```

```bash
uv run audiobook-build <story> --clone-voices
```

Always lock voices. An unlocked design drifts between paragraphs.

## 3. Tag the speakers

An ops file lists each place where the speaker changes:

```json
[{"at": "\"Wait,\"", "speaker": "Mara"},
 {"at": "she called.", "speaker": "Narrator"}]
```

`at` must match the chapter text exactly; add `"n": 2` for the second match. A tag carries on
until the next one, so switch back to `Narrator` after each speech.

```bash
uv run python ../audiobook_tts/scripts/tag_speakers.py <story>/chapters/ch01_title.md <story>/speaker_tags/ops/ch01.json <story>/speaker_tags/ch01_title.md
```

Then check for dialogue left with the narrator:

```bash
uv run python ../audiobook_tts/scripts/check_dialogue_tags.py <story>
```

## 4. Build the audio

```bash
uv run audiobook-build <story> --speakers --chapter 1 --album "Title" --author "Name"
```

Listen to the first chapter before building the rest. Use `--force` to replace an MP3.
Note which voice you gave each character, so later chapters stay consistent.

## 5. Chapter video

The cover shows first, and each image switches in at its place in the text.

Write `anchors.json`, in story order, with a short phrase that occurs exactly once:

```json
[{"image": "images/chapter01/image01.png", "after": "disappeared into it"}]
```

Estimate the switch times:

```bash
uv run python tools/estimate_switches.py <story>/chapters/ch01_title.md anchors.json --audio <story>/audiobook/ch01_title.mp3
```

Put the result in `<story>/video/ch01.json`:

```json
{"audio": "audiobook/ch01_title.mp3",
 "output": "audiobook/_video/ch01_title.mp4",
 "cover": "images/cover.jpg",
 "switches": [{"at": 12.3, "image": "images/chapter01/image01.png"}]}
```

```bash
python3 tools/render_chapter_video.py <story>/video/ch01.json
```

The times are estimates. Check a few frames, and move an image that would only appear in the
last seconds to an earlier point.
