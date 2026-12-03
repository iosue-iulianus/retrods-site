# retrods.com

The website for [RetroDS](https://github.com/iosue-iulianus/retro-ds): maps, menus & items on a live second screen for your Super Nintendo and PlayStation games.

Served by GitHub Pages from this branch's root (`CNAME`: retrods.com).

## Editing

- `page.html` is the page: edit it, then run `python3 build.py`, which writes `index.html` (the page inside a full document, with the search and social tags).
- Pictures and videos go in `media/` and are referenced as `media/<name>`.
- Open `index.html` in a browser to check it, then commit and push; Pages redeploys in about a minute.

The hero video (`media/hero-bg.mp4`) is made by the reel kit's `tools/hero.py`.
