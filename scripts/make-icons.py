"""Generate home-screen icons and social share images for each game.

Run: python3 scripts/make-icons.py
Needs Pillow and the JetBrains Mono / DejaVu Sans Mono fonts.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent

FONT_PATHS = [
    '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',
]


def font(size):
    for p in FONT_PATHS:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    raise SystemExit('no mono font found')


THEMES = {
    'gallery': dict(bg='#120b06', bg2='#2a1a0e', wall='#a8652a', floor='#5a4c40',
                    door='#c08040', hero='#ffd700', monster='#ff5544', gold='#ffee44',
                    stairs='#33dddd'),
    'tree': dict(bg='#14261a', bg2='#24442c', wall='#6f9a4c', floor='#4a6a4a',
                 door='#a0c070', hero='#f0f8e0', monster='#ff7755', gold='#ffe066',
                 stairs='#90ee90'),
    'rift': dict(bg='#0a0515', bg2='#20103a', wall='#6a3aa8', floor='#4a3a6a',
                 door='#a070d0', hero='#da70d6', monster='#55ddff', gold='#ffd966',
                 stairs='#a0e0f0'),
    'portal': dict(bg='#050505', bg2='#1a1a1a', wall='#555555', floor='#333333',
                   door='#777777', hero='#ffffff', monster='#ff5544', gold='#ffee44',
                   stairs='#33dddd'),
}


def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def radial_bg(w, h, inner, outer):
    """Soft radial glow from the center, inner color fading to outer."""
    img = Image.new('RGB', (w, h), rgb(outer))
    glow = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(glow)
    r = int(max(w, h) * 0.45)
    d.ellipse([w // 2 - r, h // 2 - r, w // 2 + r, h // 2 + r], fill=255)
    glow = glow.filter(ImageFilter.GaussianBlur(r * 0.6))
    img.paste(Image.new('RGB', (w, h), rgb(inner)), mask=glow)
    return img


def glow_text(img, xy, ch, fnt, color, blur, strength=2):
    """Draw a glyph with a soft colored glow behind it."""
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).text(xy, ch, font=fnt, fill=rgb(color) + (255,), anchor='mm')
    halo = layer.filter(ImageFilter.GaussianBlur(blur))
    for _ in range(strength):
        img.alpha_composite(halo)
    img.alpha_composite(layer)


def make_icon(theme, size, maskable=False):
    t = THEMES[theme]
    S = 1024
    img = radial_bg(S, S, t['bg2'], t['bg']).convert('RGBA')
    d = ImageDraw.Draw(img)

    # Faint floor-dot grid
    step = 128
    dot = 9
    for gy in range(step // 2, S, step):
        for gx in range(step // 2, S, step):
            d.ellipse([gx - dot, gy - dot, gx + dot, gy + dot], fill=rgb(t['floor']) + (255,))

    # Big glowing @. Maskable icons keep it inside the safe zone.
    fsize = 560 if maskable else 700
    glow_text(img, (S // 2, S // 2 - 20), '@', font(fsize), t['hero'], 40)

    return img.convert('RGB').resize((size, size), Image.LANCZOS)


# Two rooms joined by a corridor. Legend:
# # wall  . floor  + door  = corridor  @ hero  K monster  * gold  > stairs
SCENE = [
    '#######+#          ',
    '#.......#  ########',
    '#..*....+==+......#',
    '#.......#  #..K...#',
    '#...@...#  #......#',
    '#.......#  #....>.#',
    '#########  ########',
]


def make_share(theme, w=1200, h=630):
    t = THEMES[theme]
    img = radial_bg(w, h, t['bg2'], t['bg']).convert('RGBA')
    cols = max(len(r) for r in SCENE)
    rows = len(SCENE)
    cell = min((w - 160) // cols, (h - 160) // rows)
    fnt = font(int(cell * 1.05))
    ox = (w - cell * cols) // 2 + cell // 2
    oy = (h - cell * rows) // 2 + cell // 2
    colors = {'#': t['wall'], '.': t['floor'], '+': t['door'], '=': t['wall'],
              '*': t['gold'], 'K': t['monster'], '>': t['stairs'], '@': t['hero']}
    d = ImageDraw.Draw(img)
    glows = []
    for y, row in enumerate(SCENE):
        for x, ch in enumerate(row):
            if ch == ' ':
                continue
            pos = (ox + x * cell, oy + y * cell)
            draw_ch = '#' if ch == '=' else ch
            if ch in '@K*>':
                glows.append((pos, draw_ch, colors[ch]))
            else:
                d.text(pos, draw_ch, font=fnt, fill=rgb(colors[ch]) + (255,), anchor='mm')
    for pos, ch, color in glows:
        f = font(int(cell * 1.35)) if ch == '@' else fnt
        glow_text(img, pos, ch, f, color, cell * 0.35, strength=3 if ch == '@' else 1)
    return img.convert('RGB')


def make_portal_share(w=1200, h=630):
    img = radial_bg(w, h, '#161616', '#050505').convert('RGBA')
    fnt = font(300)
    for i, theme in enumerate(['gallery', 'tree', 'rift']):
        x = w // 2 + (i - 1) * 330
        glow_text(img, (x, h // 2 - 10), '@', fnt, THEMES[theme]['hero'], 30)
    return img.convert('RGB')


def write_set(theme, out_dir):
    out = ROOT / out_dir
    out.mkdir(parents=True, exist_ok=True)
    make_icon(theme, 180).save(out / 'apple-touch-icon.png')
    make_icon(theme, 192).save(out / 'icon-192.png')
    make_icon(theme, 512).save(out / 'icon-512.png')
    make_icon(theme, 512, maskable=True).save(out / 'icon-maskable-512.png')
    make_icon(theme, 64).save(out / 'favicon.png')
    share = make_portal_share() if theme == 'portal' else make_share(theme)
    share.save(out / 'og-image.png', optimize=True)
    print('wrote', out_dir)


if __name__ == '__main__':
    write_set('gallery', 'public/rogues-gallery')
    write_set('tree', 'rogue-tree')
    write_set('rift', 'dimensional-drift')
    write_set('portal', 'public')
