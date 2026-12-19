"""Frostline Plasma desktop theme: 9-slice glass SVGs (panel, dialogs/popups, tooltip, widget cards)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tokens import *
from build_colors import write

HOME = os.path.expanduser('~')
OUT = os.path.join(HOME, '.local/share/plasma/desktoptheme/Frostline')
T = 10          # corner tile size
W = 52          # tile sheet box (T + 32 + T)
OX, OY = 0, 400  # visible tiles origin
MX, MY = 80, 400  # mask tiles origin


def f(n):
    return ('%.3f' % n).rstrip('0').rstrip('.')


def corner(ox, oy, fx, fy, r, fill, fa, edge, edge_a, hi_a, hi_ra):
    """One 10x10 corner tile. fx/fy mirror the top-left drawing. Returns svg of fill + 1px edge + top highlight."""
    def P(x, y):
        return (ox + (T - x if fx else x), oy + (T - y if fy else y))

    def path(cmds):
        out = []
        for c in cmds:
            if c[0] in 'ML':
                x, y = P(c[1], c[2]); out.append(f'{c[0]}{f(x)},{f(y)}')
            elif c[0] == 'A':
                rr, s, x, y = c[1], c[2], c[3], c[4]
                x, y = P(x, y); s2 = (1 - s) if (fx ^ fy) else s
                out.append(f'A{f(rr)},{f(rr)} 0 0 {s2} {f(x)},{f(y)}')
            elif c[0] == 'Z':
                out.append('Z')
        return ''.join(out)

    g = []
    if r > 0:
        body = path([('M', 0, T), ('L', 0, r), ('A', r, 1, r, 0), ('L', T, 0), ('L', T, T), ('Z',)])
        ring = path([('M', 0, T), ('L', 0, r), ('A', r, 1, r, 0), ('L', T, 0), ('L', T, 1), ('L', r, 1),
                     ('A', r - 1, 0, 1, r), ('L', 1, T), ('Z',)])
    else:
        body = path([('M', 0, 0), ('L', T, 0), ('L', T, T), ('L', 0, T), ('Z',)])
        ring = path([('M', 0, 0), ('L', T, 0), ('L', T, 1), ('L', 1, 1), ('L', 1, T), ('L', 0, T), ('Z',)])
    g.append(f'<path d="{body}" fill="{fill}" fill-opacity="{f(fa)}"/>')
    g.append(f'<path d="{ring}" fill="{edge}" fill-opacity="{f(edge_a)}"/>')
    return ''.join(g)


def rect(x, y, w, h, fill, a):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{fill}" fill-opacity="{f(a)}"/>'


def frame_svg(r, fill, fa, edge_top, edge_side, edge_bottom, hi, margins=(4, 4, 4, 4), prefix='', oy=OY, masks=True, wrap=True, edge_color='#fff', indicator=None):
    """edge_* are the white alpha of the 1px line on that side. hi is the top highlight alpha (1px under the top edge)."""
    parts = []
    ox = OX
    # corners: edge ring alpha uses the lower of the two meeting sides unless equal
    def cedge(a, b):
        return a if a == b else max(a, b)
    corners = {
        'topleft': (0, 0, cedge(edge_top, edge_side)),
        'topright': (1, 0, cedge(edge_top, edge_side)),
        'bottomleft': (0, 1, cedge(edge_bottom, edge_side)),
        'bottomright': (1, 1, cedge(edge_bottom, edge_side)),
    }
    pos = {'topleft': (ox, oy), 'top': (ox + T, oy), 'topright': (ox + T + 32, oy),
           'left': (ox, oy + T), 'center': (ox + T, oy + T), 'right': (ox + T + 32, oy + T),
           'bottomleft': (ox, oy + T + 32), 'bottom': (ox + T, oy + T + 32), 'bottomright': (ox + T + 32, oy + T + 32)}
    for name, (fx, fy, ea) in corners.items():
        x, y = pos[name]
        inner = corner(x, y, fx, fy, r, fill, fa, edge_color, ea if r > 0 else 0, hi, r)
        if r == 0:  # square corner: each side line keeps its own alpha
            et, es = (edge_bottom, edge_side) if fy else (edge_top, edge_side)
            inner += rect(x, y + (T - 1 if fy else 0), T, 1, edge_color, et)
            inner += rect(x + (T - 1 if fx else 0), y, 1, T, edge_color, es)
        if not fy and hi:
            inner += rect(x + (0 if fx else r), y + 1, T - r, 1, '#ffffff', hi)
        parts.append(f'<g id="{prefix}{name}">{inner}</g>')
    x, y = pos['top']
    parts.append(f'<g id="{prefix}top">{rect(x, y, 32, T, fill, fa)}{rect(x, y, 32, 1, edge_color, edge_top)}{rect(x, y + 1, 32, 1, "#fff", hi) if hi else ""}</g>')
    x, y = pos['bottom']
    mark = ''
    if indicator:
        color, height = indicator
        mark = rect(x, y + T - height - 1, 32, height, color, 1)
    parts.append(f'<g id="{prefix}bottom">{rect(x, y, 32, T, fill, fa)}{rect(x, y + T - 1, 32, 1, edge_color, edge_bottom)}{mark}</g>')
    x, y = pos['left']
    parts.append(f'<g id="{prefix}left">{rect(x, y, T, 32, fill, fa)}{rect(x, y, 1, 32, edge_color, edge_side)}</g>')
    x, y = pos['right']
    parts.append(f'<g id="{prefix}right">{rect(x, y, T, 32, fill, fa)}{rect(x + T - 1, y, 1, 32, edge_color, edge_side)}</g>')
    x, y = pos['center']
    parts.append(f'<g id="{prefix}center">{rect(x, y, 32, 32, fill, fa)}</g>')

    if not masks:
        mt, mb, ml, mr = margins
        for nm, (hx, hy, hw, hh) in {'top': (20, 10, 4, mt), 'bottom': (20, 50, 4, mb), 'left': (0, 30, ml, 4), 'right': (40, 30, mr, 4)}.items():
            parts.append(f'<rect id="{prefix}hint-{nm}-margin" x="{hx}" y="{hy + oy - OY}" width="{hw}" height="{hh}"/>')
        return parts
    # blur / input mask: same silhouette, opaque shapes
    mpos = {k: (MX + (v[0] - ox), MY + (v[1] - oy)) for k, v in pos.items()}
    for name, (fx, fy, _) in corners.items():
        x, y = mpos[name]
        def P(px, py, x=x, y=y, fx=fx, fy=fy):
            return (x + (T - px if fx else px), y + (T - py if fy else py))
        if r > 0:
            a = P(0, T); b = P(0, r); c = P(r, 0); d = P(T, 0); e = P(T, T)
            sw = 1 if not (fx ^ fy) else 0
            d_ = f'M{f(a[0])},{f(a[1])}L{f(b[0])},{f(b[1])}A{r},{r} 0 0 {sw} {f(c[0])},{f(c[1])}L{f(d[0])},{f(d[1])}L{f(e[0])},{f(e[1])}Z'
            parts.append(f'<path id="mask-{name}" d="{d_}"/>')
        else:
            parts.append(f'<rect id="mask-{name}" x="{x}" y="{y}" width="{T}" height="{T}"/>')
    for name, (w, h) in {'top': (32, T), 'bottom': (32, T), 'left': (T, 32), 'right': (T, 32), 'center': (32, 32)}.items():
        x, y = mpos[name]
        parts.append(f'<rect id="mask-{name}" x="{x}" y="{y}" width="{w}" height="{h}"/>')

    mt, mb, ml, mr = margins
    hints = (f'<rect id="hint-tile-center" x="0" y="0" width="5" height="5"/>'
             f'<rect id="hint-top-margin" x="20" y="10" width="4" height="{mt}"/>'
             f'<rect id="hint-bottom-margin" x="20" y="50" width="4" height="{mb}"/>'
             f'<rect id="hint-left-margin" x="0" y="30" width="{ml}" height="4"/>'
             f'<rect id="hint-right-margin" x="40" y="30" width="{mr}" height="4"/>'
             '<rect id="hint-top-inset" x="20" y="10" width="4" height="0.00000001"/>'
             '<rect id="hint-bottom-inset" x="20" y="54" width="4" height="0.00000001"/>'
             '<rect id="hint-left-inset" x="0" y="30" width="0.00000001" height="4"/>'
             '<rect id="hint-right-inset" x="44" y="30" width="0.00000001" height="4"/>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="250" height="490" viewBox="0 0 250 490">'
            + hints + ''.join(parts) + '</svg>\n')


def tasks_svg():
    """Launchers have no base frame. Keep the running mark visible through hover."""
    states = [
        ('normal', ACCENT, 0.06, 0.0, (ACCENT, 3)),
        ('minimized', ACCENT, 0.0, 0.0, (ICON_MUTED, 2)),
        ('focus', ACCENT, SELECT_A, 0.45, (TEXT, 4)),
        ('attention', WARNING, 0.16, 0.40, (WARNING, 3)),
        ('progress', ACCENT, SELECT_HOVER_A, 0.35, None),
        ('launcher-hover', '#ffffff', HOVER, EDGE, None),
    ]
    states += [(name + '-hover', col, fa + HOVER, max(ea, EDGE), mark)
               for name, col, fa, ea, mark in states if mark]
    parts = []
    for i, (name, col, fa, ea, mark) in enumerate(states):
        parts += frame_svg(R_CTRL, col, fa, ea, ea, ea, 0.0, margins=(GAP_SM,) * 4,
                           prefix=name + '-', oy=OY + i * 60, masks=False,
                           edge_color=col, indicator=mark)
    # group expander chevrons
    chev = lambda d: f'<path d="{d}" fill="none" stroke="{TEXT_MUTED}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
    for nm, d in {'bottom': 'M4,6L8,10L12,6', 'top': 'M4,10L8,6L12,10', 'left': 'M10,4L6,8L10,12', 'right': 'M6,4L10,8L6,12'}.items():
        x = 120 + ['bottom', 'top', 'left', 'right'].index(nm) * 20
        parts.append(f'<g id="group-expander-{nm}"><rect x="{x}" y="0" width="16" height="16" fill="#000" fill-opacity="0"/><g transform="translate({x},0)">{chev(d)}</g></g>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="250" height="1020" viewBox="0 0 250 1020">'
            + ''.join(parts) + '</svg>\n')


def build():
    popup = lambda: frame_svg(R_CARD, TINT_POPUP, ALPHA_POPUP, EDGE, EDGE, EDGE, 0.08, margins=(POPUP_BORDER + POPUP_PAD,) * 4)
    card = lambda: frame_svg(R_CARD, TINT_CARD, ALPHA_CARD, EDGE, EDGE, EDGE, 0.08, margins=(CARD_PAD_Y + 1,) * 2 + (CARD_PAD_X + 1,) * 2)
    # panel: frame tier tint. The panel floats (floating=1), so it is a card shape with a full hairline edge
    tip = lambda: frame_svg(R_CARD, TINT_POPUP, ALPHA_POPUP, EDGE, EDGE, EDGE, 0.08, margins=(5, 5, 9, 9))
    panel = lambda: frame_svg(R_CARD, TINT_FRAME, ALPHA_FRAME, EDGE, EDGE, EDGE, 0.08, margins=(GAP,) * 4)

    files = {
        'dialogs/background.svg': popup(),
        'translucent/dialogs/background.svg': popup(),
        'opaque/dialogs/background.svg': popup(),
        'solid/dialogs/background.svg': popup(),
        'widgets/background.svg': card(),
        'translucent/widgets/background.svg': card(),
        'opaque/widgets/background.svg': card(),
        'solid/widgets/background.svg': card(),
        'widgets/panel-background.svg': panel(),
        'translucent/widgets/panel-background.svg': panel(),
        'opaque/widgets/panel-background.svg': panel(),
        'solid/widgets/panel-background.svg': panel(),
        'widgets/tasks.svg': tasks_svg(),
        'translucent/widgets/tasks.svg': tasks_svg(),
        'widgets/tooltip.svg': tip(),
        'translucent/widgets/tooltip.svg': tip(),
        'opaque/widgets/tooltip.svg': tip(),
        'solid/widgets/tooltip.svg': tip(),
    }
    for rel, svg in files.items():
        write(os.path.join(OUT, rel), svg)
    meta = {"KPackageStructure": "Plasma/Theme",
            "KPlugin": {"Authors": [{"Name": "Frostline"}],
                        "Description": "Frostline glass Plasma style",
                        "EnabledByDefault": True, "Id": "Frostline", "License": "LGPL-2.0-or-later",
                        "Name": "Frostline", "Version": "1.0"},
            "X-Plasma-API": "5.0"}
    write(os.path.join(OUT, 'metadata.json'), json.dumps(meta, indent=4) + '\n')


if __name__ == '__main__':
    build()
