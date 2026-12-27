# ALTERLK

[Read in English](https://alterlk.github.io/) · [中文](https://alterlk.github.io/zh/)

I keep short notes here about five projects. The [camera replay](https://alterlk.github.io/#puzzle) uses six recorded frames from [ViewTrace](https://github.com/ALTERLK/viewtrace). The second camera stops after frame two because that is when it actually took the photo.

## Working on the site

The site is plain HTML and CSS. A small script steps through the camera frames. The notes, links and explanation are still readable if scripts are disabled.

From the repository root, run `python -m http.server 8000 --bind 127.0.0.1` and open [the local site](http://127.0.0.1:8000/). No build step is needed to read the checked-in pages.

Edit `tools/notes.py` for project copy and `tools/render.py` for the page structure. Run `python -B tools/render.py` with Python 3.10 or newer to refresh both languages, their Atom feeds and the sitemap. Run `python -B tools/render.py --check` to check that generated files match the source.

## Credits

The camera frames come from the AirSimNH runs described in the [ViewTrace protocol](https://github.com/ALTERLK/viewtrace/blob/main/PROTOCOL.md). The browser loads fonts and images from this repository. Font licences are included for [Inter](assets/fonts/OFL-Inter.txt) and [JetBrains Mono](assets/fonts/OFL-JetBrainsMono.txt).
