"""Drawn cover cards (1890x810) for pages that have no photo of their own and no free photo to borrow:
line drawings in cream on the site's dark background, in the style of the atlas cards (scripts/atlas_glyphs.py).
Rule of the network: no empty covers. Own photo > freely licensed photo (Commons) > a drawn card from this script.
Businesses (stay, food, shops, producers) get photos when they join, not drawn cards.

Usage: python3 scripts/card_art.py NAME [NAME ...]   writes static/img/card-NAME.jpg (needs Playwright + Chromium)
Add a card: put its glyph list in CARDS below; glyphs come from atlas_glyphs.G or EXTRA (64x64 grid, stroked paths)."""
import os, sys, asyncio
sys.path.insert(0, os.path.dirname(__file__))
from atlas_glyphs import G

EXTRA = {
 'book': ["M8 16 C18 13 26 14 32 19 C38 14 46 13 56 16 V50 C46 47 38 48 32 53 C26 48 18 47 8 50Z", "M32 19 V53",
          "M14 24 C19 23 24 24 28 26 M14 31 C19 30 24 31 28 33 M14 38 C19 37 24 38 28 40",
          "M36 26 C40 24 45 23 50 24 M36 33 C40 31 45 30 50 31 M36 40 C40 38 45 37 50 38"],
 'quill': ["M50 6 C36 12 24 26 18 46 C30 38 42 26 50 6Z", "M18 46 L13 58", "M44 14 C36 22 28 32 22 42",
           "M8 58 H24"],
 'inkwell': ["M18 30 H46 L50 54 H14Z", "M24 30 V24 H40 V30", "M22 22 H42", "M20 44 H44"],
 'scroll': ["M14 12 H46 C50 12 52 16 52 20 V50 C52 54 48 56 44 56 H18 C14 56 12 52 12 48",
            "M14 12 C10 12 8 15 8 18 C8 21 10 24 14 24 H18 V12", "M22 22 H44 M22 29 H44 M22 36 H38",
            ("c", 38, 46, 6), "M35 46 L38 43 L41 46 L38 49Z"],
 'church': ["M12 56 H52", "M18 56 V34 H46 V56", "M14 36 L32 24 L50 36", "M26 24 C26 16 38 16 38 24",
            "M32 16 V6 M28 10 H36", "M28 56 V46 C28 42 36 42 36 46 V56", "M22 40 V46 M42 40 V46"],
 'candle': ["M26 30 H38 V58 H26Z", "M32 30 V24", "M32 24 C26 18 30 10 32 6 C34 10 38 18 32 24Z", "M22 58 H42"],
 'fountain': ["M10 58 H54", "M14 58 V22 H50 V58", "M10 22 L32 8 L54 22", "M24 30 H40 V40 H24Z", "M32 40 V46",
              "M28 46 C28 52 36 52 36 46", "M20 58 V54 H44 V58", "M30 50 V53 M34 50 V53"],
 'drops': ["M32 10 C26 22 22 28 22 34 C22 40 27 44 32 44 C37 44 42 40 42 34 C42 28 38 22 32 10Z",
           "M27 34 C27 38 30 40 33 40", "M14 46 C11 52 11 56 14 58 C17 56 17 52 14 46Z",
           "M50 46 C47 52 47 56 50 58 C53 56 53 52 50 46Z"],
 'basket': ["M8 28 H56 L50 56 H14Z", "M18 28 C18 12 46 12 46 28", "M10 38 H54 M12 47 H52", "M24 28 L26 56 M40 28 L38 56 M32 28 V56"],
 'bread': ["M8 40 C8 24 56 24 56 40 C56 46 52 50 46 50 H18 C12 50 8 46 8 40Z", "M18 32 L22 40 M28 29 L32 38 M38 29 L42 38 M47 32 L50 39"],
 'scales': ["M32 8 V52", "M22 56 H42 M26 52 H38", "M12 16 H52", "M12 16 L6 34 M12 16 L18 34 M52 16 L46 34 M52 16 L58 34",
            "M4 34 C4 42 20 42 20 34Z", "M44 34 C44 42 60 42 60 34Z", ("c", 32, 8, 2.5, 1)],
 'bow': ["M16 6 C40 18 40 46 16 58", "M16 6 V58", "M8 32 H54", "M48 26 L56 32 L48 38", "M12 28 L8 32 L12 36"],
 'gradcap': ["M4 26 L32 14 L60 26 L32 38Z", "M16 32 V46 C16 52 48 52 48 46 V32", "M54 29 V44", ("c", 54, 47, 3, 1)],
 'coins': ["M14 52 C14 48 50 48 50 52 C50 56 14 56 14 52Z", "M14 52 V46 C14 42 50 42 50 46 V52",
           "M14 46 C14 50 50 50 50 46", "M18 40 V34 C18 30 46 30 46 34 V40 M18 34 C18 38 46 38 46 34",
           "M18 40 C18 43 46 43 46 40", "M22 28 V22 C22 18 42 18 42 22 V28 M22 22 C22 26 42 26 42 22", "M22 28 C22 31 42 31 42 28"],
 'wind': ["M6 20 H38 C46 20 48 10 42 8 C38 6 34 9 35 13", "M4 32 H50 C58 32 60 42 54 45 C49 47 45 43 47 39",
          "M10 44 H30 C37 44 39 52 34 54 C30 56 27 53 28 50", "M44 22 H58 M40 26 H52"],
 'lantern': ["M24 14 H40 L44 22 H20Z", "M32 14 V8 M28 8 H36", "M22 22 H42 V50 H22Z", "M18 50 H46 V56 H18Z",
             "M32 30 C28 36 29 42 32 44 C35 42 36 36 32 30Z", "M22 22 L26 50 M42 22 L38 50"],
 'heart': ["M32 54 C20 44 8 36 8 24 C8 15 15 10 22 10 C27 10 30 13 32 17 C34 13 37 10 42 10 C49 10 56 15 56 24 C56 36 44 44 32 54Z",
           "M14 30 H24 L28 22 L34 38 L38 30 H50"],
 'clock': [("c", 32, 32, 24), "M32 18 V32 L22 38", "M32 10 V13 M32 51 V54 M10 32 H13 M51 32 H54", ("c", 32, 32, 2, 1)],
 'siren': ["M32 58 V31", "M23 58 H41", ("c", 32, 25, 6), "M26 22 L12 13 V37 L26 28", "M38 22 L52 13 V37 L38 28",
           "M32 19 V13 M28 13 H36", "M7 18 C4 22 4 28 7 32", "M57 18 C60 22 60 28 57 32", "M26 44 H38"],
 'noon': [("c", 32, 32, 24), "M32 14 V32", "M29 20 L32 14 L35 20", "M32 51 V54 M10 32 H13 M51 32 H54", ("c", 32, 32, 2, 1)],
 'easel': ["M14 14 H50 V40 H14Z", "M32 14 V6", "M22 40 L14 60 M42 40 L50 60 M32 40 V54", "M10 44 H54", "M18 36 L27 24 L34 32 L39 27 L46 36", ("c", 41, 20, 2.5)],
 'palette': ["M32 10 C16 10 6 20 6 32 C6 45 17 54 29 54 C35 54 36 50 34 46 C32 41 35 38 40 38 H50 C56 38 58 34 58 29 C57 18 46 10 32 10Z",
             ("c", 18, 28, 3.5), ("c", 27, 19, 3.5), ("c", 39, 19, 3.5), ("c", 48, 27, 3.5), ("c", 18, 40, 3.5)],
 'limit30': [("c", 32, 24, 20), ("c", 32, 24, 15.5), "M32 44 V60 M24 60 H40",
             "M23 19 C24 16.5 30 16.5 30 20.5 C30 23 27 23.8 25.5 23.8 C27 23.8 30.4 24.6 30.4 27.6 C30.4 32 23.5 32 22.6 29",
             "M37.5 17.5 C34 17.5 33.4 21 33.4 24.5 C33.4 28 34 31.4 37.5 31.4 C41 31.4 41.6 28 41.6 24.5 C41.6 21 41 17.5 37.5 17.5Z"],
 'bridge': ["M4 42 H60", "M4 47 H60", "M20 56 V14 M44 56 V14", "M20 14 L5 42 M20 22 L11 42 M20 14 L32 42 M20 22 L27 42",
            "M44 14 L32 42 M44 22 L37 42 M44 14 L59 42 M44 22 L53 42", "M6 58 C10 55 14 61 18 58 C22 55 26 61 30 58 C34 55 38 61 42 58 C46 55 50 61 58 58"],
 'cone': ["M28 10 H36 L46 50 H18Z", "M25.5 20 H38.5 M23 30 H41 M20.5 40 H43.5", "M10 50 H54 V56 H10Z"],
 'crosier': ["M32 14 V60", "M32 14 C32 6 22 4 18 10 C16 14 20 18 24 16", "M32 14 C32 6 42 4 46 10 C48 14 44 18 40 16",
             "M26 24 H38"],
 'scissors': [("c", 20, 49, 7), ("c", 44, 49, 7), "M24 43 L46 8", "M40 43 L18 8", ("c", 32, 28, 1.6, 1)],
 'snowflake': ["M32 6 V58", "M9.5 19 L54.5 45", "M9.5 45 L54.5 19", "M26 10 L32 16 L38 10", "M26 54 L32 48 L38 54",
               "M11 27 L19 24 L17 16", "M53 37 L45 40 L47 48", "M11 37 L19 40 L17 48", "M53 27 L45 24 L47 16"],
 'bolt': ["M37 6 L16 36 H30 L26 58 L48 26 H34 L37 6Z"],
 'pylon': ["M22 58 L29 8 H35 L42 58", "M12 18 H52", "M16 30 H48", "M26 36 L39 50 M38 36 L25 50 M27 22 L37 30 M37 22 L27 30",
           "M12 18 V23 M52 18 V23 M16 30 V35 M48 30 V35", "M18 58 H46"],
 'medcross': ["M25 8 H39 V25 H56 V39 H39 V56 H25 V39 H8 V25 H25 Z"],
}
CARDS = {  # name -> glyphs left to right (the middle one is drawn larger)
 'pahomije': ['inkwell', 'book', 'quill'],
 'teofan': ['scroll', 'church', 'crosier'],
 'raka-milosevic': ['bow', 'deer', 'church'],
 'stari-majdan-spring': ['oakleaf', 'fountain', 'drops'],
 'shops': ['bread', 'basket', 'scales'],
 'student-scholarships': ['book', 'gradcap', 'coins'],
 'storm-wind': ['tree', 'wind', 'lantern'],
 'water-cut': ['lantern', 'fountain', 'drops'],
 'budget-hearing': ['scroll', 'scales', 'coins'],
 'redar': ['lantern', 'quill', 'fountain'],
 'blood-donation': ['drops', 'heart', 'clock'],
 'lafarge-plan': ['quill', 'scroll', 'clock'],
 'baric-aid': ['drops', 'heart', 'basket'],
 'siren-test': ['noon', 'siren', 'tree'],
 'art-sale': ['palette', 'easel', 'heart'],
 'road-limit-30': ['cone', 'limit30', 'bridge'],
 'buy-local': ['bread', 'basket', 'heart'],
 'art-sale-result': ['palette', 'easel', 'coins'],
 'winter-workshops': ['book', 'snowflake', 'scissors'],
 'power-cut': ['pylon', 'bolt', 'clock'],
 'health-holidays': ['snowflake', 'medcross', 'clock'],
}

def svg(glyphs, bg=('#2b4a3c', '#1d382c'), ink='#f2ead8'):
    W, H = 1890, 810
    n = len(glyphs); out = []
    xs = [W * (i + 1) / (n + 1) for i in range(n)]
    for i, (g, x) in enumerate(zip(glyphs, xs)):
        big = (i == n // 2); s = 7.0 if big else 5.0
        parts = []
        for p in (G.get(g) or EXTRA[g]):
            if isinstance(p, tuple):
                _, cx, cy, r, *f = p
                parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ink if f else "none"}"/>')
            else:
                parts.append(f'<path d="{p}"/>')
        out.append(f'<g transform="translate({x - 32 * s:.1f},{H / 2 - 32 * s:.1f}) scale({s})" stroke-width="{1.9 if big else 2.2}">{"".join(parts)}</g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<defs><radialGradient id="g" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></radialGradient></defs>'
            f'<rect width="{W}" height="{H}" fill="url(#g)"/><rect x="30" y="30" width="{W - 60}" height="{H - 60}" fill="none" stroke="{ink}" stroke-opacity=".35" stroke-width="2"/>'
            f'<g fill="none" stroke="{ink}" stroke-linecap="round" stroke-linejoin="round">{"".join(out)}</g></svg>')

async def render(names, outdir, **kw):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1890, 'height': 810})
        for n in names:
            await pg.set_content(f'<html><body style="margin:0">{svg(CARDS[n], **kw)}</body></html>')
            path = os.path.join(outdir, f'card-{n}.png'); await pg.screenshot(path=path)
            from PIL import Image
            Image.open(path).convert('RGB').save(path[:-4] + '.jpg', quality=90); os.remove(path); print('card', path[:-4] + '.jpg')
        await b.close()

if __name__ == '__main__':
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    names = sys.argv[1:] or list(CARDS)
    asyncio.run(render(names, os.path.join(root, 'static', 'img')))
