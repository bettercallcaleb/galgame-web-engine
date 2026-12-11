<div align="center">

# Starlight Signal: The Last Station

### Three lives. One last train. A town at a crossroads.

A free, English-language romantic visual novel and small-town mystery built with **Galgame Web Engine**.

[![Download game](https://img.shields.io/badge/DOWNLOAD-PLAY%20OFFLINE-c89b56?style=for-the-badge)](https://github.com/bettercallcaleb/galgame-web-engine/releases/download/starlight-v2.0.0/Starlight-Signal.html)

**v2.0 · 2.3 MB · About 15 minutes per playthrough · No installation · Play offline**

[Releases](https://github.com/bettercallcaleb/galgame-web-engine/releases) · [Game source](examples/starlight/) · [简体中文](README.zh-CN.md) · [Engine documentation](#build-your-own-visual-novel)

<img src="docs/screenshots/starlight-title.webp" alt="Actual title screen at Bellweather railway station" width="100%">

</div>

## A town on the edge of goodbye

After four years away, you return to Bellweather to collect your late father's belongings. The coastal station is scheduled to close on Monday. Your former first love has a letter for you, the café owner is facing a difficult decision, and a researcher needs your help finding a missing agreement.

The last train leaves at 11:40. You have one evening to decide what is worth saving, whom you want beside you, and whether going home has to mean staying there.

## Meet the cast

<img src="docs/screenshots/starlight-cast.webp" alt="Actual in-game character profiles of Elena, Maya, Iris and Owen" width="100%">

| Character | Story |
| --- | --- |
| **Elena** | Your first love, now pursuing her own future at a mountain observatory. Can a relationship survive the distance? |
| **Maya** | A warm, quick-witted café owner caught between her family's legacy and her own ambitions. |
| **Iris** | A meticulous researcher looking for evidence that could change Bellweather's future. A new connection begins in the archives. |
| **Owen** | The stationmaster and your father's former colleague, who holds memories and records you never knew existed. |

<div align="center">
<img src="docs/screenshots/starlight-maya.webp" alt="Actual gameplay with Maya at her café" width="49%">
<img src="docs/screenshots/starlight-iris.webp" alt="Actual gameplay with Iris in the archive" width="49%">
</div>

## Choose your own path

<img src="docs/screenshots/starlight-routes.webp" alt="Actual branching choice between the three heroine routes" width="100%">

Three distinct romance routes, an investigation into the station's history, a family-memory subplot, and a hidden community ending. Earlier choices change what evidence you can gather and which conclusions you can reach.

- **168 story nodes**, approximately 6,900 English words across all routes.
- **96 complete choice combinations**, six decisions per playthrough and five endings.
- **14 illustrated scenes**, character profiles, and unlockable artwork.
- Around 3,300–3,430 words on a single route, or about 15 minutes at 220 words per minute. Actual time depends on reading speed and choices.
- Autosave, manual save slots, rollback, history, auto-play, read-only skip and ambient rain audio.

<img src="docs/screenshots/starlight-elena.webp" alt="Actual dialogue with Elena" width="100%">

## How to play

1. [Download Starlight-Signal.html](https://github.com/bettercallcaleb/galgame-web-engine/releases/download/starlight-v2.0.0/Starlight-Signal.html).
2. Open the downloaded file in a modern browser.
3. Select **Start**. Click the scene or press Enter / Space to advance. Choose your answers to shape the ending.

No Python, Node.js, local server, sign-in or additional assets are needed. Progress is stored locally in browsers that allow file-origin storage; otherwise, saves last for the session. Version 2 uses a separate save namespace from the original short story.

## Mobile layout

<div align="center">
  <img src="docs/screenshots/starlight-mobile-title.webp" alt="Actual mobile title screen" width="32%">
  <img src="docs/screenshots/starlight-mobile-choice.webp" alt="Actual mobile route choice" width="32%">
</div>

Mobile browser support for opening downloaded HTML varies. All screenshots on this page were captured from the running game, not from concept art.

---

## Build your own visual novel

Starlight Signal is a playable showcase for **Galgame Web Engine**, a lightweight, MIT-licensed browser visual novel engine. The engine uses plain HTML, CSS, JavaScript and JSON: no framework, bundler or database.

| Story | Presentation | Player features |
| --- | --- | --- |
| Branching dialogue and conditional routes | Backgrounds, sprites, portraits and CGs | Save/load, autosave, rollback and history |
| Variables, effects, chapters and endings | BGM/SFX hooks, rain ambience | Auto-play, skip, gallery and unlocks |

### Run the engine starter

```bash
git clone https://github.com/bettercallcaleb/galgame-web-engine.git
cd galgame-web-engine
./start.sh --port 10000
```

Open `http://127.0.0.1:10000`. Windows users can run `start.bat 10000`. Any static HTTP server also works.

The starter is separate from Starlight Signal and uses its own save namespace.

### Customize and package

- Edit `story/story.json` for the starter or [the Starlight Signal story](examples/starlight/story.json).
- Register art in `js/engine-art.js` and customize the CSS.
- Read the [story schema](docs/STORY_SCHEMA.md), [architecture](docs/ARCHITECTURE.md) and [asset guide](docs/ASSETS.md).
- Rebuild the standalone Starlight Signal example with `python3 build/package_starlight.py`.

Validate changes with:

```bash
python3 build/audit_story.py
python3 -m pip install pillow
python3 build/audit_assets.py
python3 build/audit_starlight.py
```

See [example build instructions](examples/starlight/README.md) for the browser smoke test, and [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## License and artwork

The engine source and documentation are MIT licensed. Starlight Signal is a free engine-evaluation game featuring locally generated illustrations. See the [artwork notice](NOTICE.md) and [asset provenance](examples/starlight/assets/provenance.json) for the artwork's scope. No model weights are distributed.

If you enjoy the game or find the engine useful, a star is always appreciated.
