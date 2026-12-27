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

The five newer videos (`christmas-banned`, `roman-toilet`, `fake-spies`, `man-in-a-box`, `island-warship`) use the new drawing style and share `code/lik/`. Build them the same way, for example `./code/roman-toilet/build.sh`. About 2.5 minutes each on 2 CPU cores.

| File in `code/lik/` | What it does |
|---|---|
| `lik3.py`, `telo2.py` | The approved 2D characters: `person()`, arms, hands, legs, clothes that settle late, steps, camera, light (`foc`), dust, the "Follow for more true stories" label (`pil`) |
| `glumci.py`, `town.py` | The cast and their clothes |
| `rprops.py`, `sprops.py`, `props.py`, `xprops.py` | Objects and backgrounds |
| `zvuk.py`, `ljudi.npz` | Sound effects and crowd voices |
| `glas.py`, `petlja.py`, `muz.py`, `vrh.py` | Newer way (Dec 27, last three videos): several voices, word times, music and sound that wrap around for a seamless loop, peak limiter |

Each video folder also has `PLAN.md` (what moves, where the light is, camera and sound for every shot) and `zvuci.py` (its sound effects). `render.py` writes the times of all events to `ev.json`, so picture and sound always match.

For a new video, copy the newest folder, write `PLAN.md` first, then change the lines in `vo.py`, the matching `TXT`, `SH`, `EV`, `cam()` and `scene()` in `render.py`, and the effects in `zvuci.py`. If the narration is remade, check that the word list in `vo.json` still matches `TXT`.

Rules: the first frame is never black, captions always say the voice is AI, and every fact needs a source.
