# malfoid-audiobook-kit

Make a multi-voice audiobook, and chapter videos, from your own Markdown chapters.
Everything runs on your machine.

## What is in here

- `docs/method.md`: the whole process, step by step.
- `voices/`: 90 ready-made synthetic voices, each with a sample clip. See `voices/README.md`.
- `example/`: a tiny original story, tagged and ready to build.
- `samples/`: what the example sounds like.
- `tools/`: estimate image switch times and render a chapter video.

## Quick start

You need `ffmpeg`, [uv](https://docs.astral.sh/uv/), and an Apple Silicon or CUDA machine.
Clone the builder next to this repo:

```bash
git clone https://github.com/rhedak/audiobook_tts.git ../audiobook_tts
```

```bash
cd ../audiobook_tts && uv sync --extra omnivoice --extra heteronyms
```

Then, from `audiobook_tts`, build the example:

```bash
.venv/bin/audiobook-build ../malfoid-audiobook-kit/example --speakers --album "The Last Ferry" --author "Example"
```

The MP3 appears in `example/audiobook/`.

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
