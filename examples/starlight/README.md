# Starlight Signal: The Last Station (v2.0)

An English visual novel about three relationships, a father's memory, and the future of a coastal railway station.

![Actual gameplay](../../docs/screenshots/starlight-routes.webp)

**Play offline:** download [Starlight-Signal.html](https://github.com/bettercallcaleb/galgame-web-engine/releases/download/starlight-v2.0.0/Starlight-Signal.html), save it locally, and open it in a modern desktop browser. No installation, server, account or network connection is required. Mobile browser file-opening support varies.

- 168 story nodes, five endings, six decision points per route and 96 complete choice combinations.
- Approximately 3,300–3,430 words per playthrough (about 15 minutes at 220 words/minute); roughly 6,900 words across the complete script.
- Four character profiles, 14 original scene illustrations, rain ambience, history, rollback, saves and an unlockable gallery.
- Click the scene or press Enter/Space to advance. Choices are clickable. Escape returns to the title.
- Saves are browser-local and isolated from the starter and the v1 game. Browsers that disallow file-origin storage retain progress only for the current session.

The original [v1.0 release](https://github.com/bettercallcaleb/galgame-web-engine/releases/tag/starlight-v1.0.0) remains available.

## Build

From the repository root:

```sh
python3 build/audit_starlight.py
python3 build/package_starlight.py
```

The package embeds the existing engine, story, theme and WebP illustrations into a single HTML file. The original engine starter remains unchanged.

Optional developer browser test, with Playwright and Chromium installed:

```sh
node tests/starlight_smoke.cjs
```

The test exercises all 96 choice combinations through the actual browser runtime, all five endings, save/load, rollback, ending replay, gallery, history, character profiles and mobile layout with networking disabled.

## Artwork

This is a free engine-evaluation demo. The scene illustrations were rendered locally from original prompts with Qwen Image 2.1 Turbo, whose model checkpoint is subject to a research/evaluation license. No model weights, third-party character art or model code are distributed here. The MIT license covers the engine source; this example makes no additional commercial-use grant for the artwork. See [asset provenance](assets/provenance.json).
