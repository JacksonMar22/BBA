# Basketball Bench App

A courtside bench tracker for the iPad: game clock and shot clock, play calls and points per possession, opponent plays stamped with the game clock, player and opponent fouls, lineups, timeouts, and a season record.

## What's here

| Path | What it is |
| --- | --- |
| `index.html` | The main app, as one page. This is the file to edit. |
| `build_app.py` | Builds the Home Screen version in `docs/` from `index.html`. |
| `docs/` | The Home Screen (installable, works offline) version: `index.html`, `manifest.json`, `sw.js` for offline use, and the app icons. |

## Making a change

1. Edit `index.html`.
2. Run `python3 build_app.py` to rebuild `docs/index.html`.
3. Commit both.

`docs/index.html` is generated, so don't edit it by hand: the next build overwrites it.

## Installing on the iPad

GitHub Pages serves the `docs/` folder at https://jacksonmar22.github.io/Basketball-Bench-App/ (Settings → Pages → Deploy from a branch → `main`, `/docs`). Open that link in Safari, then tap Share → Add to Home Screen. After the first visit it opens with no internet. Games are saved on the iPad itself; use Settings → Back up all games to keep a copy.
