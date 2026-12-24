# Past Survival Guide

Animated videos about everyday history.

- `*.mp4`: finished videos
- `posts/`: title, captions, settings and **approval status** for each video
- `code/`: the scripts that make the videos

## Who does what

- Claude chat: script, sources, animation, voice, music, captions. Puts everything here.
- Claude Duet: schedules through Buffer and Metricool, checks that posts went out, tracks views.
- Stefan approves each video. Nothing is scheduled while its file in `posts/` says WAITING.

## How to make a video

Needs Python 3, ffmpeg, cairo and the Lilita One font (`code/LilitaOne*.ttf`).

    mkdir -p ~/.fonts && cp code/Lilita*.ttf ~/.fonts/ && fc-cache -f
    pip install -r code/requirements.txt
    ./code/medieval-inn/build.sh          # picture only, uses the saved sound
    ./code/medieval-inn/build.sh voice    # also makes new narration and music

About 1 minute for the picture on 2 CPU cores. `voice` downloads the speech models the first time.

| File | What it does |
|---|---|
| `vo.py` | Narration (Supertonic, voice M5) and the time of each word |
| `mus.py` | Music and sound effects, mixed with the narration |
| `render.py` | Scenes, light and captions. `python3 render.py s 3 10 20` draws test stills at those seconds |
| `film.py` | Shared characters and shapes |

For a new video, copy the folder, then change the lines in `vo.py`, the matching `TXT`, `SH` and `scene()` in `render.py`, and the effect times in `mus.py`. If the narration is remade, check that the word list in `vo.json` still matches `TXT`.

Rules: the first frame is never black, captions always say the voice is AI, and every fact needs a source.
