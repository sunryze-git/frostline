"""Frostline repository artwork: README SVGs, the social card and the web fonts for the Pages site.

Every SVG embeds the wallpaper and its own font subsets as data URIs, so it renders the same
inside GitHub's <img> sandbox. Glass is drawn the way the theme defines it: a blurred copy of the
wallpaper clipped to the panel, a tint, a 1px edge and an inset top highlight. No shadows.

Run from build/:  python3 -I build_repo_art.py
Writes docs/img/*.svg, docs/img/social.png (needs rsvg-convert), docs/img/wallpaper.png, docs/fonts/*.woff
"""
import base64
import io
import os
import shutil
import subprocess
import sys
from xml.sax.saxutils import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tokens import *
from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WALL = os.path.join(ROOT, 't3', 'frostline.png')
IMG = os.path.join(ROOT, 'docs', 'img')
FONTDIR = os.path.join(ROOT, 'docs', 'fonts')


def fc(pattern):
    return subprocess.check_output(['fc-match', '-f', '%{file}', pattern], text=True)


FACES = {
    'sans': (fc('IBM Plex Sans:style=Regular'), 400, FONT),
    'semi': (fc('IBM Plex Sans:style=SemiBold'), 600, FONT),
    'mono': (fc('Maple Mono NF:style=Regular'), 400, FONT_MONO),
}
_fonts = {k: TTFont(v[0]) for k, v in FACES.items()}
SANS_STACK = "'IBM Plex Sans', sans-serif"
MONO_STACK = "'Maple Mono NF', monospace"


def text_width(s, size, face):
    f = _fonts[face]
    cmap, hmtx, upm = f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm
    return sum(hmtx[cmap[ord(c)]][0] for c in s) * size / upm


def font_data(face, chars):
    opts = subset.Options()
    opts.flavor = 'woff'
    opts.layout_features = ['kern', 'liga']
    opts.notdef_outline = True
    opts.drop_tables += ['meta']
    f = TTFont(FACES[face][0])
    sub = subset.Subsetter(opts)
    sub.populate(text=''.join(sorted(chars)))
    sub.subset(f)
    f.flavor = 'woff'
    buf = io.BytesIO()
    f.save(buf)
    return buf.getvalue()


def b64(data):
    return base64.b64encode(data).decode()


def hexa(h):
    return h


class Svg:
    def __init__(self, w, h, title, desc, wall_scale=4, wall_x=0, wall_y=0, blur=14):
        self.w, self.h, self.title, self.desc = w, h, title, desc
        self.scale, self.wx, self.wy, self.blur = wall_scale, wall_x, wall_y, blur
        self.defs, self.body = [], []
        self.used = {k: set() for k in FACES}
        self.n = 0

    # ---- primitives
    def raw(self, s):
        self.body.append(s)

    def text(self, x, y, s, size, fill=TEXT, face='sans', anchor='start', opacity=None):
        self.used[face].update(s)
        fam = MONO_STACK if face == 'mono' else SANS_STACK
        op = f' fill-opacity="{opacity}"' if opacity is not None else ''
        self.raw(f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{FACES[face][1]}" '
                 f'font-size="{size}" fill="{fill}"{op} text-anchor="{anchor}">{escape(s)}</text>')

    def rect(self, x, y, w, h, fill=None, op=1, r=0, stroke=None, sop=1, sw=1):
        a = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"'
        a += f' fill="{fill}" fill-opacity="{op}"' if fill else ' fill="none"'
        if stroke:
            a += f' stroke="{stroke}" stroke-opacity="{sop}" stroke-width="{sw}"'
        self.raw(a + '/>')

    def line(self, x1, y1, x2, y2, op, color='#fff', sw=1):
        self.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
                 f'stroke-opacity="{op}" stroke-width="{sw}" shape-rendering="crispEdges"/>')

    # ---- glass
    def glass(self, x, y, w, h, tint, alpha, r=0, sides='all', edge=EDGE, blur=True):
        """Blurred wallpaper + tint + 1px edge + inset top highlight. sides='r' draws one divider."""
        self.n += 1
        cid = f'c{self.n}'
        self.defs.append(f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>')
        if blur:
            self.raw(f'<g clip-path="url(#{cid})"><use href="#wallblur"/></g>')
        self.rect(x, y, w, h, tint, alpha, r)
        self.line(x + r, y + .5, x + w - r, y + .5, .08)
        if sides == 'all':
            self.rect(x + .5, y + .5, w - 1, h - 1, None, r=max(r - .5, 0), stroke='#fff', sop=edge)
        else:
            for s in sides:
                if s == 'r':
                    self.line(x + w - .5, y, x + w - .5, y + h, DIVIDER)
                if s == 'l':
                    self.line(x + .5, y, x + .5, y + h, DIVIDER)
                if s == 'b':
                    self.line(x, y + h - .5, x + w, y + h - .5, DIVIDER)
                if s == 't':
                    self.line(x, y + .5, x + w, y + .5, DIVIDER)

    def frame(self, x, y, w, h, **k):
        self.glass(x, y, w, h, TINT_FRAME, ALPHA_FRAME, 0, **k)

    def card(self, x, y, w, h):
        self.glass(x, y, w, h, TINT_CARD, ALPHA_CARD, R_CARD)

    def popup(self, x, y, w, h):
        self.glass(x, y, w, h, TINT_POPUP, ALPHA_POPUP, R_CARD)

    def inset(self, x, y, w, h, r=R_CTRL, fill_op=.04, edge=.10):
        self.rect(x, y, w, h, '#fff', fill_op, r)
        self.rect(x + .5, y + .5, w - 1, h - 1, None, r=max(r - .5, 0), stroke='#fff', sop=edge)

    def chip(self, x, y, label, size=16, selected=False, h=32):
        w = round(text_width(label, size, 'sans') + 28)
        if selected:
            self.rect(x, y, w, h, ACCENT, .20, R_CTRL)
            self.rect(x + .5, y + .5, w - 1, h - 1, None, r=R_CTRL - .5, stroke=ACCENT, sop=.55)
        else:
            self.inset(x, y, w, h)
        self.text(x + 14, y + h / 2 + size * .35, label, size, TEXT)
        return w

    # ---- output
    def render(self):
        wall = b64(open(WALL, 'rb').read())
        face_css = ''
        for face, chars in self.used.items():
            if not chars:
                continue
            fam = FACES[face][2]
            face_css += (f"@font-face{{font-family:'{fam}';font-weight:{FACES[face][1]};"
                         f"src:url(data:font/woff;base64,{b64(font_data(face, chars))}) format('woff');}}")
        iw, ih = 320 * self.scale, 180 * self.scale
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}" role="img" aria-labelledby="t d">'
                f'<title id="t">{escape(self.title)}</title><desc id="d">{escape(self.desc)}</desc>'
                f'<defs><style>{face_css}</style>'
                f'<filter id="blur" x="0" y="0" width="1" height="1" color-interpolation-filters="sRGB">'
                f'<feGaussianBlur stdDeviation="{self.blur}" edgeMode="duplicate"/>'
                f'<feColorMatrix type="saturate" values="1.35"/></filter>'
                f'<image id="wall" href="data:image/png;base64,{wall}" x="{self.wx}" y="{self.wy}" '
                f'width="{iw}" height="{ih}" preserveAspectRatio="none" image-rendering="optimizeSpeed" '
                f'style="image-rendering:pixelated"/>'
                f'<g id="wallblur" filter="url(#blur)"><use href="#wall"/></g>'
                + ''.join(self.defs) + '</defs>'
                f'<rect width="{self.w}" height="{self.h}" fill="{CANVAS}"/>'
                f'<use href="#wall"/>')
        return head + ''.join(self.body) + '</svg>\n'

    def save(self, name):
        os.makedirs(IMG, exist_ok=True)
        path = os.path.join(IMG, name)
        open(path, 'w').write(self.render())
        return path


def swatch(s, x, y, color, name, w=108):
    s.rect(x, y, 48, 48, color, 1, R_CTRL, stroke='#fff', sop=EDGE)
    s.text(x, y + 72, name, 16, TEXT_MUTED)
    s.text(x, y + 94, color, 16, PLACEHOLDER, 'mono')
    return x + w


def hero():
    s = Svg(1280, 420, 'Frostline', 'A dark frosted-glass theme for T3 Code and KDE Plasma, over a pixel-art snowy sunset.',
            wall_y=-200)
    s.card(48, 56, 640, 308)
    s.text(80, 148, 'Frostline', 76, TEXT, 'semi')
    s.text(82, 192, 'A dark glass theme for T3 Code and KDE Plasma', 24, TEXT_MUTED)
    s.line(80, 222, 656, 222, SEAM)
    x = 80
    for i, label in enumerate(['T3 Code', 'KDE Plasma', 'GTK 3 and 4', 'Kvantum']):
        x += s.chip(x, 246, label, 17, selected=(i == 0)) + 10
    s.text(80, 322, '#7fb4d8', 18, ACCENT, 'mono')
    s.text(80 + round(text_width('#7fb4d8', 18, 'mono')) + 14, 322,
           'blur 22px \u00b7 radius 4 and 3 \u00b7 no shadows', 18, PLACEHOLDER, 'mono')
    # a small popup showing the state policy
    px, py, pw = 884, 236, 348
    s.popup(px, py, pw, 128)
    rows = [('Default', None), ('Hover', .08), ('Selected', .20)]
    for i, (label, a) in enumerate(rows):
        ry = py + 8 + i * 38
        if a is not None:
            s.rect(px + 8, ry, pw - 16, 34, ACCENT if label == 'Selected' else '#fff', a, R_CTRL)
        if label == 'Selected':
            s.rect(px + 8, ry + 4, 2, 26, ACCENT, 1)
        s.text(px + 24, ry + 23, label, 18, TEXT)
    return s.save('hero.svg')


def palette():
    s = Svg(1280, 560, 'Frostline palette', 'Frostline color roles: accent, text, surfaces, glass tints, border, code and severity colors.',
            wall_y=-120)
    s.card(48, 32, 1184, 496)

    def group(x, y, label, items):
        s.text(x, y, label, 18, ACCENT, 'semi')
        cx = x
        for color, name in items:
            cx = swatch(s, cx, y + 20, color, name)
        return cx

    y = 80
    group(80, y, 'Accent', [(ACCENT, 'accent'), (ACCENT_HOVER, 'hover'), (ACCENT_FG, 'on accent')])
    group(500, y, 'Text', [(TEXT, 'text'), (TEXT_MUTED, 'muted'), (PLACEHOLDER, 'placeholder'), (ICON_MUTED, 'icon')])
    y = 232
    group(80, y, 'Surfaces', [(CANVAS, 'canvas'), (CHROME, 'chrome'), (SURFACE, 'surface'),
                              (SURFACE_RAISED, 'raised'), (SURFACE_OVERLAY, 'overlay')])
    group(700, y, 'Glass tints', [(TINT_FRAME, 'frame'), (TINT_CARD, 'card'), (TINT_POPUP, 'popup')])
    y = 384
    group(80, y, 'Edge and code', [(BORDER, 'border'), (CODE_BG, 'code')])
    group(380, y, 'Error', [(ERROR, 'error'), (ERROR_FG, 'text'), (ERROR_SURFACE, 'surface')])
    group(720, y, 'Warning', [(WARNING, 'warning'), (WARNING_FG, 'text'), (WARNING_SURFACE, 'surface')])
    group(1060, y, 'Success', [(SUCCESS, 'success')])
    return s.save('palette.svg')


def tiers():
    s = Svg(1280, 400, 'Frostline glass tiers', 'Frame, card, control, popup and inset surfaces over the blurred wallpaper.',
            wall_y=-150)
    specs = [
        ('Frame', TINT_FRAME, 'sidebar, header', ['tint #0c101a', 'alpha 80%', 'edge .40 one side', 'radius 0']),
        ('Card', TINT_CARD, 'messages, composer', ['tint #0e141e', 'alpha 66%', 'edge .16', 'radius 4']),
        ('Control', TINT_CARD, 'pills, buttons', ['tint #0e141e', 'alpha 64%', 'edge .16', 'radius 3']),
        ('Popup', TINT_POPUP, 'menus, dialogs', ['tint #121622', 'alpha 74%', 'edge .16', 'radius 4']),
        ('Inset', None, 'inside glass', ['white .04', 'no blur', 'edge .10', 'radius 3']),
    ]
    x = 48
    for i, (name, tint, use, lines) in enumerate(specs):
        w, y, h = 224, 48, 304
        if name == 'Frame':
            s.frame(x, y, w, h, sides='r')
        elif name == 'Card':
            s.card(x, y, w, h)
        elif name == 'Control':
            s.glass(x, y, w, h, TINT_CARD, ALPHA_CARD, R_CTRL)
        elif name == 'Popup':
            s.popup(x, y, w, h)
        else:
            s.card(x, y, w, h)
            s.inset(x + 16, y + 126, w - 32, h - 142)
        s.text(x + 20, y + 52, name, 30, TEXT, 'semi')
        s.text(x + 20, y + 84, use, 17, TEXT_MUTED)
        s.line(x + 20, y + 106, x + w - 20, y + 106, SEAM)
        if name == 'Inset':
            ty = y + 160
        else:
            ty = y + 142
        for j, ln in enumerate(lines):
            s.text(x + 20 if name != 'Inset' else x + 32, ty + j * 30, ln, 17, TEXT, 'mono')
        x += w + 16
    return s.save('tiers.svg')


def states():
    s = Svg(1280, 440, 'Frostline states', 'Hover, pressed, selected, selected and hovered, disabled, keyboard focus, and severity alerts.',
            wall_y=-60)
    s.popup(48, 40, 520, 360)
    rows = [('Default', None, ''), ('Hover', '#fff', '.08'), ('Pressed', '#fff', '.13'),
            ('Selected', ACCENT, '.20'), ('Selected, hovered', ACCENT, '.26'), ('Disabled', None, 'transparent')]
    for i, (label, col, a) in enumerate(rows):
        ry = 56 + i * 48
        if col:
            s.rect(56, ry, 504, 42, col, float(a), R_CTRL)
        if col == ACCENT:
            s.rect(56, ry + 6, 2, 30, ACCENT, 1)
        s.text(80, ry + 28, label, 21, PLACEHOLDER if label == 'Disabled' else TEXT)
        s.text(544, ry + 28, a, 18, PLACEHOLDER, 'mono', 'end')
    # focus and controls
    s.card(600, 40, 632, 168)
    s.text(628, 84, 'Keyboard focus', 21, TEXT, 'semi')
    s.inset(628, 108, 150, 56)
    s.text(703, 143, 'Button', 20, TEXT, anchor='middle')
    s.inset(800, 108, 150, 56)
    s.rect(802, 110, 146, 52, None, r=R_CTRL, stroke=ACCENT, sw=2)
    s.text(875, 143, 'Focused', 20, TEXT, anchor='middle')
    s.text(974, 143, '2px #7fb4d8, inset', 17, PLACEHOLDER, 'mono')
    # severity
    sev = [('Error', ERROR, ERROR_FG, ERROR_SURFACE, '244,163,163,.42'),
           ('Warning', WARNING, WARNING_FG, WARNING_SURFACE, '248,223,174,.40'),
           ('Success', SUCCESS, SUCCESS_FG, SUCCESS_SURFACE, '163,220,180,.40'),
           ('Info', ACCENT, TEXT, None, '127,180,216,.45')]
    for i, (name, col, fg, surf, border) in enumerate(sev):
        ax = 600 + (i % 2) * 320
        ay = 224 + (i // 2) * 92
        s.rect(ax, ay, 312, 84, surf or ACCENT, .85 if surf else SELECT_A, R_CARD)
        s.rect(ax + .5, ay + .5, 311, 83, None, r=R_CARD - .5, stroke=col, sop=.5)
        s.text(ax + 20, ay + 36, name, 21, fg, 'semi')
        s.text(ax + 20, ay + 64, 'edge rgba(' + border + ')', 15, TEXT_MUTED, 'mono')
    return s.save('states.svg')


def social():
    s = Svg(1280, 640, 'Frostline', 'Frostline, a dark glass theme for T3 Code and KDE Plasma.', wall_y=-80, blur=16)
    s.card(200, 168, 880, 304)
    s.text(640, 292, 'Frostline', 112, TEXT, 'semi', 'middle')
    s.text(640, 346, 'A dark glass theme for T3 Code and KDE Plasma', 28, TEXT_MUTED, anchor='middle')
    s.line(240, 380, 1040, 380, SEAM)
    labels = ['T3 Code', 'KDE Plasma', 'GTK 3 and 4', 'Kvantum']
    widths = [round(text_width(l, 20, 'sans') + 28) for l in labels]
    x = 640 - (sum(widths) + 12 * (len(labels) - 1)) / 2
    for i, l in enumerate(labels):
        x += s.chip(round(x), 402, l, 20, selected=(i == 0), h=40) + 12
    return s.save('social.svg')


def web_assets():
    os.makedirs(FONTDIR, exist_ok=True)
    ascii_chars = {chr(c) for c in range(32, 127)} | {'·', '×'}
    for face, name in (('sans', 'plex-sans-400'), ('semi', 'plex-sans-600'), ('mono', 'maple-mono-400')):
        open(os.path.join(FONTDIR, name + '.woff'), 'wb').write(font_data(face, ascii_chars))
    shutil.copyfile(WALL, os.path.join(IMG, 'wallpaper.png'))


if __name__ == '__main__':
    os.makedirs(IMG, exist_ok=True)
    out = [hero(), palette(), tiers(), states(), social()]
    web_assets()
    rsvg = shutil.which('rsvg-convert')
    if rsvg:
        subprocess.check_call([rsvg, '-w', '1280', '-o', os.path.join(IMG, 'social.png'), os.path.join(IMG, 'social.svg')])
        os.remove(os.path.join(IMG, 'social.svg'))
        out.pop()
    for p in out:
        print(p, os.path.getsize(p))
