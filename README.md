# Past Survival Guide

Animated videos about everyday history.

- `*.mp4`: finished videos
- `queue.md`: what to post, when and where, with all titles, captions and hashtags
- `code/`: the scripts that make the videos

## Who does what

- **Claude chat** makes the videos: topic, sources, script, voice, animation, editing. Puts each mp4 on `main` and keeps `queue.md` correct. Does not schedule or publish, and does not touch Buffer or Metricool.
- **Claude Duet** posts: reads `queue.md`, sends the video to Buffer, shows Stefan the schedule and schedules only after he approves. Tracks views.
- **Stefan** approves.

Parts of one story are separate items in the queue, marked to go out the same day.

Never put API keys, passwords or tokens here. No file over 100 MB.

## How to make a video

Needs Python 3, ffmpeg, cairo and the Lilita One font (`code/LilitaOne*.ttf`).

    mkdir -p ~/.fonts && cp code/Lilita*.ttf ~/.fonts/ && fc-cache -f
    pip install -r code/requirements.txt
    ./code/medieval-inn/build.sh          # picture only, uses the saved sound
    ./code/medieval-inn/build.sh voice    # also makes new narration and music

About 1 minute for the picture on 2 CPU cores. `voice` downloads the speech models the first time.

| File | What it does |
|---|---|
| `vo.py` | Narration and the time of each word. Supertonic, voice M5; `man-in-a-box` uses Kokoro, voice am_michael (set `KOKORO` to the folder with the two model files) |
| `mus.py` | Music and sound effects, mixed with the narration |
| `render.py` | Scenes, light and captions. `python3 render.py s 3 10 20` draws test stills at those seconds |
| `film.py` | Shared characters and shapes |

The newer videos (`christmas-banned`, `roman-toilet`, `fake-spies`, `man-in-a-box`, `island-warship`) share `code/eng.py` and `code/film.py`. Build them the same way, for example `./code/roman-toilet/build.sh`.

For a new video, copy the newest folder, then change the lines in `vo.py`, the matching `TXT`, `SH` and `scene()` in `render.py`, and the effect times in `mus.py`. If the narration is remade, check that the word list in `vo.json` still matches `TXT`.

Rules: the first frame is never black, captions always say the voice is AI, and every fact needs a source.
