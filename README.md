# malfoid-audiobook-kit

Make a multi-voice audiobook, and chapter videos, from your own Markdown chapters.
Everything runs on your machine.

## What is in here

- `docs/method.md`: the whole process, step by step.
- `voices/`: 104 ready-made synthetic voices, each with a sample clip. See `voices/README.md`.
- `example/`: a tiny original story, tagged and ready to build.
- `samples/`: what the example sounds like.
- `tools/`: estimate image switch times and render a chapter video.

## Quick start

You need `ffmpeg`, [uv](https://docs.astral.sh/uv/), and an Apple Silicon or CUDA machine.

```bash
uv sync
```

```bash
uv run audiobook-build example --speakers --album "The Last Ferry" --author "Example"
```

The MP3 appears in `example/audiobook/`. The first build downloads the speech model.

## Built on audiobook_tts

The building is done by [audiobook_tts](https://github.com/rhedak/audiobook_tts), by the same author.
`uv sync` installs it. Clone it next to this repo as well to get the helpers that make the process smoother:

```bash
git clone https://github.com/rhedak/audiobook_tts.git ../audiobook_tts
```

- [`scripts/tag_speakers.py`](https://github.com/rhedak/audiobook_tts/blob/main/scripts/tag_speakers.py):
  turns a short list of speaker changes into a tagged chapter.
- [`scripts/check_dialogue_tags.py`](https://github.com/rhedak/audiobook_tts/blob/main/scripts/check_dialogue_tags.py):
  finds dialogue left in the wrong voice.
- [`create-audiobook`](https://github.com/rhedak/audiobook_tts/blob/main/.claude/skills/create-audiobook/SKILL.md) and
  [`audiobook-speakers`](https://github.com/rhedak/audiobook_tts/blob/main/.claude/skills/audiobook-speakers/SKILL.md):
  skills that let a coding agent such as Claude Code walk you through the whole book.
- [Web app](https://rhedak.github.io/audiobook_tts/): a browser version with no install. It uses
  Microsoft's online voices, not the voices in this kit.

## About the voices

The voices were designed with [OmniVoice](https://github.com/k2-fsa/OmniVoice) from text
descriptions. No recording of a real person was used. Do not use these tools to imitate real people.

**Non-commercial use only.** OmniVoice's pre-trained model is licensed CC-BY-NC
([model card](https://huggingface.co/k2-fsa/OmniVoice)). Treat the voices here, and audio you make
with the model, the same way.

## Your text

Only narrate text you wrote, or that its author has said you may narrate and share.

Some voice names and their one-line sample clips come from a Harry Potter fan story,
*Draconia Malfoy and the Boy Who Said No* by nomoontwo, shared with the author's permission.
This is unofficial fan work, not affiliated with or endorsed by J.K. Rowling or Warner Bros.
