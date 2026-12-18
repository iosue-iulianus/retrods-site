# retrods.com

The website for [RetroDS](https://github.com/iosue-iulianus/retro-ds): maps, menus & items on a live second screen for your Super Nintendo and PlayStation games.

Served by GitHub Pages from this branch's root (`CNAME`: retrods.com).

## Editing

- `page.html` is the page: edit it, then run `python3 build.py`, which writes `index.html` (the page inside a full document, with the search and social tags).
- Pictures and videos go in `media/` and are referenced as `media/<name>`.
- `press/page.html` is the press kit (retrods.com/press, linked in the menu and footer); `build.py` writes `press/index.html` from it the same way. Its reels, screenshots and logos are in `media/press/`, and the home page's 2.0 reel uses the same files.
- Open `index.html` in a browser to check it, then commit and push; Pages redeploys in about a minute.

The hero video (`media/hero-bg.mp4`) is made by the reel kit's `tools/hero.py`.
