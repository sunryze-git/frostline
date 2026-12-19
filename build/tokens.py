"""Frostline design tokens for KDE. Values come from frostline-design-language.md (T3 build.py + frostline.json)."""

ACCENT = '#7fb4d8'
ACCENT_HOVER = '#9cc6e3'
ACCENT_FG = '#0e1420'
TEXT = '#e8ecf2'
TEXT_MUTED = '#cdd4df'
PLACEHOLDER = '#a5aebd'
ICON_MUTED = '#a6afbe'
CANVAS = '#141824'
CHROME = '#10131c'
SURFACE = '#161b26'
SURFACE_RAISED = '#1c2230'
SURFACE_OVERLAY = '#1a2030'
BORDER = '#7d889f'
CODE_BG = '#0a0c12'
TERM_FG = '#dfe5ee'
TERM_SELECTION = '#2b3b52'
SELECTED_ROW = '#26364d'
ERROR, ERROR_FG, ERROR_SURFACE = '#ec9494', '#f4a3a3', '#3a2228'
WARNING, WARNING_FG, WARNING_SURFACE = '#ecc684', '#f8dfae', '#3a3122'
SUCCESS, SUCCESS_FG, SUCCESS_SURFACE = '#8fd0a9', '#9fd9b5', '#1f3329'

# glass tints (rgb) and alpha at the default 80% glass
TINT_FRAME = '#0c101a'
TINT_CARD = '#0e141e'
TINT_POPUP = '#121622'
ALPHA_FRAME = 0.80
ALPHA_CARD = 0.80 * 0.82
ALPHA_POPUP = 0.80 * 0.92

R_CARD = 4
R_CTRL = 3
BLUR_PX = 22

EDGE = 0.16
EDGE_HOVER = 0.26
SEAM = 0.10
DIVIDER = 0.40
HOVER = 0.08
PRESS = 0.13
SELECT_A = 0.20
SELECT_HOVER_A = 0.26


def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def kde(h):
    return '{},{},{}'.format(*rgb(h))


def mix(a, b, t):
    """a over b at alpha t -> hex."""
    ra, rb = rgb(a), rgb(b)
    return '#%02x%02x%02x' % tuple(round(ra[i] * t + rb[i] * (1 - t)) for i in range(3))


# ---- spacing, measured from T3's computed styles (127.0.0.1 web UI, 96 dpi) ----
FONT = 'IBM Plex Sans'
FONT_MONO = 'Maple Mono NF'
FONT_PX, FONT_SM_PX = 14, 12            # text-sm / text-xs; line-heights 20 / 16
FONT_PT, FONT_SM_PT = 10.5, 9.0
LINE_H, LINE_SM_H = 20, 16
CONTROL_H, CONTROL_SM_H = 28, 24         # buttons, inputs, selects, rows in menus; compact buttons
CONTROL_PAD_X = 9                        # horizontal padding inside a 1px border
ICON_BTN = 28
ICON = 16
POPUP_BORDER, POPUP_PAD = 1, 4           # popup list padding
ITEM_H, ITEM_PAD_X, ITEM_PAD_Y = 28, 8, 4
CARD_PAD_Y, CARD_PAD_X = 12, 16          # settings rows, reply cards
PILL_PAD_Y, PILL_PAD_X = 4, 12
HEADER_H, HEADER_PAD_X = 52, 20
SIDEBAR_W, SIDEBAR_PAD = 256, 8
ROW_PAD_Y, ROW_PAD_X = 8, 10             # sidebar thread rows
FOOTER_H = 44
SWITCH_W, SWITCH_H, SWITCH_PAD, THUMB = 30, 18, 2, 14
GAP, GAP_SM, GAP_XS = 8, 6, 4
