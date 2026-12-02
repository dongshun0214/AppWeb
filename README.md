# AppWeb

Personal site that introduces my web apps: GainLog, GreenLog, PokeLog, PxRuler.

- `index.html` – home (icons, auto-playing preview carousel, hamburger menu)
- `gainlog.html`, `greenlog.html`, `pokelog.html`, `pxruler.html` – one page per app (title + themed background for now)
- `js/site.js` – app list (names, colours, links) at the top, carousel + menu logic
- `css/site.css` – all styles
- `screenshots/` – original uploads: `GainLog-1.png`, `GainLog-icon.png`, ...
- `assets/` – web-sized copies + background art (generated, see below)

## Adding / changing screenshots
1. Upload the new files to `screenshots/` (name: `App-1.png`, `App-2.png`, ..., icon: `App-icon.png`).
2. Run `python3 tools/optimize.py` to refresh `assets/shots` and `assets/icons`.

## Background art
`python3 tools/make_bg.py` regenerates `assets/bg/<app>/*.svg` (corner illustrations for each app theme).
