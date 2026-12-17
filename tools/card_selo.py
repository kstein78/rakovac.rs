#!/usr/bin/env python3
"""Drawn cover card for vajska.rs / provala.rs (selo engine) in the site's palette, with any glyphs from
rakovac.rs (scripts/atlas_glyphs.G + EXTRA in scripts/card_art.py) or the engine's own.

Lives in rakovac.rs branch news-monitor. Copy it out (git show origin/news-monitor:tools/card_selo.py > card_selo.py),
then run from the SITE root (vajska.rs or provala.rs), RAKOVAC = path to a rakovac.rs checkout of main:
  python3 card_selo.py RAKOVAC NAME glyph1,glyph2,glyph3 '#bg1,#bg2' '#ink'
  vajska:  '#5e1d22,#3e1015' '#f7efe0'      provala: '#0e4657,#08303d' '#eef7f6'
Writes static/img/card-NAME.jpg (Playwright + Chromium). Then add card-NAME to data/photos.yaml
(author: <site>, license: ilustracija / illustration, alt + alt_sr/alt_cyr/alt_hr/alt_ru)."""
import sys, os, asyncio, importlib.util

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m); return m

rak, name, glyphs, bg, ink = sys.argv[1], sys.argv[2], sys.argv[3].split(','), tuple(sys.argv[4].split(',')), sys.argv[5]
eng_dir = os.path.join(os.getcwd(), 'themes', 'selo', 'scripts')
sys.path.insert(0, eng_dir)
eng = load(os.path.join(eng_dir, 'card_art.py'), 'eng_card_art')
sys.path.insert(0, os.path.join(rak, 'scripts'))
src = load(os.path.join(rak, 'scripts', 'card_art.py'), 'rak_card_art')
for k, v in src.EXTRA.items():
    eng.EXTRA.setdefault(k, v)
# Glyphs that live only here (64x64 grid, stroked paths)
LOCAL = {
 'firtree': ["M32 10 L22 24 H27 L17 37 H24 L12 51 H52 L40 37 H47 L37 24 H42 Z", "M28 51 V59 H36 V51",
             "M32 3 L33.4 6.4 L37 6.6 L34.2 8.9 L35.2 12.4 L32 10.4 L28.8 12.4 L29.8 8.9 L27 6.6 L30.6 6.4Z",
             ("c", 32, 22, 1.6, 1), ("c", 27, 32, 1.6, 1), ("c", 37, 33, 1.6, 1), ("c", 22, 46, 1.6, 1), ("c", 33, 44, 1.6, 1), ("c", 43, 46, 1.6, 1)],
 'gingerbread': [("c", 32, 15, 10), "M24 23 C18 25 12 24 8 24 C4 25 4 32 9 33 C15 34 20 33 23 33 C23 40 18 47 16 52 C15 58 23 61 26 56 L32 45 L38 56 C41 61 49 58 48 52 C46 47 41 40 41 33 C44 33 49 34 55 33 C60 32 60 25 56 24 C52 24 46 25 40 23",
                 ("c", 28, 13, 1.4, 1), ("c", 36, 13, 1.4, 1), "M27 18 C29 21 35 21 37 18", ("c", 32, 30, 1.6, 1), ("c", 32, 37, 1.6, 1)],
 'mug': ["M14 26 H44 V48 C44 53 41 56 36 56 H22 C17 56 14 53 14 48Z", "M44 31 H49 C56 31 56 46 49 46 H44",
         "M22 20 C19 16 25 13 22 8", "M30 20 C27 16 33 13 30 8", "M38 20 C35 16 41 13 38 8",
         "M29 34 V48 M23 37.5 L35 44.5 M35 37.5 L23 44.5"],
}
for k, v in LOCAL.items():
    eng.EXTRA.setdefault(k, v)
eng.CARDS[name] = glyphs
asyncio.run(eng.render([name], os.path.join(os.getcwd(), 'static', 'img'), bg=bg, ink=ink))
