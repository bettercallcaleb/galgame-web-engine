# Starlight Signal

An English short visual novel about a late-night reunion at a coastal railway station.

![Actual gameplay](../../docs/screenshots/starlight-choice.webp)

**Play offline:** download [Starlight-Signal.html](https://github.com/bettercallcaleb/galgame-web-engine/releases/download/starlight-v1.0.0/Starlight-Signal.html), save it locally, and open it in a modern desktop browser. No installation, server, account or network connection is required. Mobile browser file-opening support varies.

- 38 story nodes, three endings and seven choice options.
- Five original scene illustrations, rain ambience, history, rollback, saves and an unlockable gallery.
- Click the scene or press Enter/Space to advance. Choices are clickable. Escape returns to the title.
- Saves are browser-local and isolated from the starter demo. Browsers that disallow file-origin storage retain progress only for the current session.

## Build

From the repository root:

```sh
python3 build/package_starlight.py
```

The package embeds the existing engine, story, theme and WebP illustrations into a single HTML file. The original starter remains unchanged.

Optional developer browser test, with Playwright and Chromium installed:

```sh
node tests/starlight_smoke.cjs
```

The test exercises all 12 choice combinations, all endings, save/load, rollback, gallery, history and mobile layout with networking disabled.

## Artwork

This is a free engine-evaluation demo. The scene illustrations were rendered locally from original prompts with Qwen Image 2.1 Turbo, whose model checkpoint is subject to a research/evaluation license. No model weights, third-party character art or model code are distributed here. The MIT license covers the engine source; this example makes no additional commercial-use grant for the artwork. See [asset provenance](assets/provenance.json).
