<div align="center">

# Starlight Signal

### One letter. One night. Three possible futures.

A free, English-language romantic visual novel built with **Galgame Web Engine**.

[![Download game](https://img.shields.io/badge/DOWNLOAD-PLAY%20OFFLINE-c89b56?style=for-the-badge)](https://github.com/bettercallcaleb/galgame-web-engine/releases/download/starlight-v1.0.0/Starlight-Signal.html)

**867 KB · Windows / macOS / Linux · No installation · No internet required**

[Releases](https://github.com/bettercallcaleb/galgame-web-engine/releases) · [Game source](examples/starlight/) · [简体中文](README.zh-CN.md) · [Engine documentation](#build-your-own-visual-novel)

<img src="docs/screenshots/starlight-title.webp" alt="Starlight Signal actual title screen: a rain-soaked coastal railway platform at night" width="100%">

</div>

## The story

The last train is delayed. Rain falls over a quiet coastal station, and a message from someone you haven't seen in years lights up your phone.

Elena is waiting in a small railway café. She has a letter, an opportunity far from home, and something she has been trying to tell you.

Before the train leaves, you must decide what the two of you mean to each other. Will you make a promise, leave the future open, or finally say goodbye?

## Your choices shape the ending

<img src="docs/screenshots/starlight-choice.webp" alt="Actual gameplay: Elena talks about her new job and the player chooses how to respond" width="100%">

Every decision matters. Listen, respond, and discover three different endings in a short, self-contained story.

- **38 story nodes** and three endings to discover.
- **Five original illustrated scenes**, from a rainy café to the coast at sunrise.
- English dialogue, branching choices, and ambient rain audio.
- Autosave, manual save slots, rollback, dialogue history, auto-play and read-only skip.
- Unlockable scene gallery and ending collection.

## How to play

1. [Download Starlight-Signal.html](https://github.com/bettercallcaleb/galgame-web-engine/releases/download/starlight-v1.0.0/Starlight-Signal.html).
2. Open the downloaded file in your browser.
3. Select **Start**. Click the scene or press Enter / Space to advance the dialogue.

No Python, Node.js, local server, sign-in or additional assets are needed. Progress is stored locally in browsers that allow file-origin storage; otherwise, saves last for the session.

## Designed for small screens, too

<div align="center">
  <img src="docs/screenshots/starlight-mobile-title.webp" alt="Actual mobile title screen" width="32%">
  <img src="docs/screenshots/starlight-mobile-choice.webp" alt="Actual mobile dialogue and choice screen" width="32%">
</div>

The game adapts to portrait screens. Mobile browser support for opening downloaded HTML files varies.

*All screenshots above were captured from the running game, not from concept art.*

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
```

See [example build instructions](examples/starlight/README.md) for the browser smoke test, and [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## License and artwork

The engine source and documentation are MIT licensed. Starlight Signal is a free engine-evaluation game featuring locally generated illustrations. See the [artwork notice](NOTICE.md) and [asset provenance](examples/starlight/assets/provenance.json) for the artwork's scope. No model weights are distributed.

If you enjoy the game or find the engine useful, a star is always appreciated.
