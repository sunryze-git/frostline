"""Frostline for GTK3 / GTK4 / libadwaita: gtk.css from the same tokens (colors.css stays managed by KDE's color sync)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tokens import *
from build_colors import write

HOME = os.path.expanduser('~')


def rgba(h, a):
    r, g, b = rgb(h)
    return f'rgba({r},{g},{b},{a:g})'


def white(a):
    return f'rgba(255,255,255,{a:g})'


CTRL = rgba(TINT_CARD, round(ALPHA_CARD * 0.8 / 0.82, 3))
CARD = rgba(TINT_CARD, round(ALPHA_CARD, 3))
POPUP = rgba(TINT_POPUP, round(ALPHA_POPUP, 3))
FRAME = rgba(TINT_FRAME, ALPHA_FRAME)
VIEW = rgba(TINT_CARD, 0.25)
ACC = rgba(ACCENT, SELECT_A)
ACC_H = rgba(ACCENT, SELECT_HOVER_A)

def common(popup_surface):
    return f"""@import 'colors.css';

/* libadwaita named colors */
@define-color accent_color {ACCENT};
@define-color accent_bg_color {ACCENT};
@define-color accent_fg_color {ACCENT_FG};
@define-color destructive_color {ERROR};
@define-color destructive_bg_color {ERROR};
@define-color destructive_fg_color {ACCENT_FG};
@define-color success_color {SUCCESS};
@define-color success_bg_color {SUCCESS};
@define-color warning_color {WARNING};
@define-color warning_bg_color {WARNING};
@define-color error_color {ERROR};
@define-color error_bg_color {ERROR};
@define-color window_bg_color {TINT_FRAME};
@define-color window_fg_color {TEXT};
@define-color view_bg_color {TINT_CARD};
@define-color view_fg_color {TEXT};
@define-color headerbar_bg_color {TINT_FRAME};
@define-color headerbar_fg_color {TEXT};
@define-color headerbar_border_color {white(DIVIDER)};
@define-color headerbar_backdrop_color {CHROME};
@define-color card_bg_color {TINT_CARD};
@define-color card_fg_color {TEXT};
@define-color popover_bg_color {TINT_POPUP};
@define-color popover_fg_color {TEXT};
@define-color dialog_bg_color {TINT_POPUP};
@define-color dialog_fg_color {TEXT};
@define-color sidebar_bg_color {CHROME};
@define-color sidebar_fg_color {TEXT};
@define-color sidebar_backdrop_color {CHROME};
@define-color sidebar_border_color {white(DIVIDER)};
@define-color shade_color rgba(0,0,0,0);
@define-color scrollbar_outline_color rgba(0,0,0,0);

/* Match T3's 14px body text and 12px secondary text. */
window {{ font-family: "{FONT}"; font-size: {FONT_PT:g}pt; }}
.dim-label, .caption, .subtitle {{ font-size: {FONT_SM_PT:g}pt; }}
window, window.background {{ background-color: {FRAME}; color: {TEXT}; }}

/* controls: 3px radius, 1px hairline, translucent fills, no shadows */
button, entry, spinbutton, spinbutton button, combobox button, menubutton > button, .linked > button {{
  border-radius: {R_CTRL}px; box-shadow: none; text-shadow: none; background-image: none;
}}
button {{ background-color: {CTRL}; border: 1px solid {white(EDGE)}; color: {TEXT}; min-height: {LINE_H}px; padding: 3px {CONTROL_PAD_X}px; }}
button:hover {{ background-color: {rgba('#1a2434', .72)}; border-color: {white(EDGE_HOVER)}; }}
button:focus {{ outline-color: {ACCENT}; outline-style: solid; outline-width: 2px; outline-offset: -2px; }}
button:active, button:checked {{ background-color: {ACC}; border-color: {rgba(ACCENT, .35)}; }}
button:disabled {{ color: {PLACEHOLDER}; }}
button.suggested-action, button.default {{ background-color: {ACCENT}; color: {ACCENT_FG}; border-color: {ACCENT}; }}
button.suggested-action:hover, button.default:hover {{ background-color: {ACCENT_HOVER}; }}
button.flat, toolbar button, headerbar button.flat {{ background-color: transparent; border-color: transparent; }}
button.flat:hover, toolbar button:hover {{ background-color: {white(HOVER)}; border-color: {white(EDGE)}; }}
button.flat:active, button.flat:checked, toolbar button:active, toolbar button:checked {{ background-color: {ACC}; border-color: {rgba(ACCENT, .35)}; }}

entry, spinbutton {{ background-color: {white(0.04)}; border: 1px solid {white(0.10)}; color: {TEXT}; }}
textview, .view, treeview.view, list, listview, columnview {{ background-color: {VIEW}; color: {TEXT}; }}
textview, treeview.view {{ border: 1px solid {white(EDGE)}; border-radius: {R_CARD}px; }}
entry, spinbutton {{ min-height: {LINE_H}px; padding: 3px {CONTROL_PAD_X}px; }}
entry:focus, spinbutton:focus-within {{ border-color: {ACCENT}; box-shadow: inset 0 0 0 1px {ACCENT}; }}
entry selection, text selection {{ background-color: {SELECTED_ROW}; color: {TEXT}; }}

check, radio {{ border-radius: {R_CTRL}px; background-image: none; background-color: {white(0.04)}; border: 1px solid {white(EDGE)}; box-shadow: none; }}
radio {{ border-radius: 100%; }}
check:checked, radio:checked, check:indeterminate {{ background-color: {ACCENT}; border-color: {ACCENT}; color: {ACCENT_FG}; }}
switch {{ border-radius: {R_CTRL}px; background-image: none; background-color: {white(0.04)}; border: 1px solid {white(EDGE)}; box-shadow: none; min-width: {SWITCH_W - 2}px; min-height: {SWITCH_H - 2}px; padding: 0; margin: 0; }}
switch:checked {{ background-color: {ACCENT}; border-color: {ACCENT}; }}
switch image {{ min-width: 0; min-height: 0; margin: 0 -1px; }}
switch slider {{ min-width: {THUMB}px; min-height: {THUMB}px; margin: 0; padding: 0; border-radius: 2px; background-image: none; background-color: {TEXT}; box-shadow: none; border: 0; }}

scale trough {{ background-color: {white(0.16)}; border: 0; border-radius: 2px; min-height: 4px; }}
scale highlight {{ background-color: {ACCENT}; border-radius: 2px; }}
scale slider {{ background-image: none; background-color: {ACCENT}; border: 0; border-radius: {R_CTRL}px; box-shadow: none; }}
progressbar trough {{ background-color: {white(0.04)}; border: 1px solid {white(0.10)}; border-radius: {R_CTRL}px; }}
progressbar progress {{ background-color: {ACCENT}; border: 0; border-radius: {R_CTRL}px; }}
scrollbar slider {{ background-color: {white(0.26)}; border-radius: 2px; min-width: 6px; min-height: 6px; }}
scrollbar slider:hover {{ background-color: {white(0.40)}; }}
scrollbar trough {{ background-color: transparent; border: 0; }}

/* lists and rows: translucent state fills, 3px */
row, list row, .navigation-sidebar > row {{ border-radius: {R_CTRL}px; min-height: {ITEM_H - 2 * ITEM_PAD_Y}px; padding: {ITEM_PAD_Y}px {ITEM_PAD_X}px; }}
row:hover, treeview.view:hover {{ background-color: {white(HOVER)}; }}
row:selected, row:selected:hover, treeview.view:selected, .view:selected {{ background-color: {ACC}; color: {TEXT}; }}
row:selected:hover, treeview.view:selected:hover {{ background-color: {ACC_H}; }}
row:active {{ background-color: {white(PRESS)}; }}
menuitem, modelbutton {{ border-radius: {R_CTRL}px; }}
menuitem:hover, modelbutton:hover {{ background-color: {white(HOVER)}; }}
menuitem:active, modelbutton:checked {{ background-color: {ACC}; }}

/* popups: popup tier, 4px, no shadow */
menu, .menu, .popup, tooltip, {popup_surface} {{
  background-color: {POPUP}; border: 1px solid {white(EDGE)}; border-radius: {R_CARD}px; box-shadow: none; color: {TEXT};
}}
menu, {popup_surface} {{ padding: {POPUP_PAD}px; }}
menuitem, modelbutton {{ min-height: {LINE_H}px; padding: {ITEM_PAD_Y}px {ITEM_PAD_X}px; }}
tooltip.background label {{ color: {TEXT}; }}
.dialog, dialog.background {{ background-color: {POPUP}; border-radius: {R_CARD}px; }}
/* Only card surfaces get a frame. Generic nested frames stay borderless. */
.card {{ background-color: {CARD}; border: 1px solid {white(EDGE)}; border-radius: {R_CARD}px; padding: {CARD_PAD_Y}px {CARD_PAD_X}px; }}
notebook > header > tabs > tab {{ border-radius: {R_CTRL}px; }}
notebook > header > tabs > tab:checked {{ background-color: {ACC}; }}
notebook > header > tabs > tab:hover:not(:checked) {{ background-color: {white(HOVER)}; }}
separator {{ background-color: {white(SEAM)}; }}

/* frames: header and side bars at the frame tier, divider on the content edge */
headerbar, .titlebar {{ background-color: {FRAME}; background-image: none; box-shadow: none; border: 0; border-bottom: 1px solid {white(DIVIDER)}; border-radius: 0; color: {TEXT}; min-height: {HEADER_H - 1}px; padding-left: {HEADER_PAD_X}px; padding-right: {HEADER_PAD_X}px; }}
.sidebar, placessidebar, stacksidebar {{ background-color: {FRAME}; border-right: 1px solid {white(DIVIDER)}; }}
"""

GTK3_EXTRA = """
window.csd, window.csd decoration { box-shadow: none; border-radius: %dpx; }
window.csd decoration { border: 1px solid %s; }
""" % (R_CARD, white(EDGE))

GTK4_EXTRA = """
popover.background { background: transparent; border: 0; box-shadow: none; padding: 0; }
window.csd, window.csd decoration, window.solid-csd { box-shadow: none; border-radius: %dpx; }
window.csd { border: 1px solid %s; }
""" % (R_CARD, white(EDGE))


def build():
    write(os.path.join(HOME, '.config/gtk-3.0/gtk.css'), common("popover.background") + GTK3_EXTRA)
    write(os.path.join(HOME, '.config/gtk-4.0/gtk.css'), common("popover > contents") + GTK4_EXTRA)


if __name__ == '__main__':
    build()
