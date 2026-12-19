"""Frostline Kvantum theme: generated SVG + kvconfig. Every fill/edge/radius comes from tokens.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tokens import *
from build_colors import write

HOME = os.path.expanduser('~')
OUT = os.path.join(HOME, '.config/Kvantum/Frostline')

CELLS = []          # svg fragments
_pos = [0, 0, 0]    # x, y, row height
SHEET_W = 600


def f(n):
    return ('%.3f' % n).rstrip('0').rstrip('.')


def place(w, h):
    x, y, rh = _pos
    if x + w > SHEET_W:
        x, y, rh = 0, y + rh + 4, 0
    _pos[:] = [x + w + 4, y, max(rh, h)]
    return x, y


def cell(id_, w, h, body):
    """A named element whose bounds are exactly w x h (a transparent rect pins them)."""
    x, y = place(w, h)
    CELLS.append(f'<g id="{id_}" transform="translate({x},{y})"><rect width="{w}" height="{h}" fill="#000" fill-opacity="0"/>{body}</g>')


def col(hexc, a):
    return f'fill="{hexc}" fill-opacity="{f(a)}"'


def box_slices(name, state, n, r, fill, fa, edge, ea, ew=1, edge2=None):
    """9-slice box: interior `name-state` and slices `name-state-<pos>`. fill/edge = (hex, alpha) via args.
    The 1px (ew) ring sits on the outside; corners carry both fill and ring."""
    r = min(r, n)
    cell(f'{name}-{state}', 8, 8, f'<rect width="8" height="8" {col(fill, fa)}/>')
    S = 8
    for pos in ['top', 'bottom', 'left', 'right']:
        w, h = (S, n) if pos in ('top', 'bottom') else (n, S)
        b = f'<rect width="{w}" height="{h}" {col(fill, fa)}/>'
        e = {'top': (0, 0, w, ew), 'bottom': (0, h - ew, w, ew), 'left': (0, 0, ew, h), 'right': (w - ew, 0, ew, h)}[pos]
        b += f'<rect x="{e[0]}" y="{e[1]}" width="{e[2]}" height="{e[3]}" {col(edge, ea)}/>'
        if name == 'itemview' and state == 'toggled' and pos == 'left':
            b += f'<rect width="2" height="{h}" fill="{ACCENT}"/>'
        cell(f'{name}-{state}-{pos}', w, h, b)
    for pos, (fx, fy) in {'topleft': (0, 0), 'topright': (1, 0), 'bottomleft': (0, 1), 'bottomright': (1, 1)}.items():
        def P(x, y):
            return (n - x if fx else x, n - y if fy else y)
        sw = 1 if not (fx ^ fy) else 0
        sw_in = 1 - sw

        def pt(x, y):
            a, b = P(x, y); return f'{f(a)},{f(b)}'
        if r > 0:
            body = f'M{pt(0, n)}L{pt(0, r)}A{f(r)},{f(r)} 0 0 {sw} {pt(r, 0)}L{pt(n, 0)}L{pt(n, n)}Z'
            ri = r - ew
            if ri > 0:
                ring = (f'M{pt(0, n)}L{pt(0, r)}A{f(r)},{f(r)} 0 0 {sw} {pt(r, 0)}L{pt(n, 0)}L{pt(n, ew)}L{pt(r, ew)}'
                        f'A{f(ri)},{f(ri)} 0 0 {sw_in} {pt(ew, r)}L{pt(ew, n)}Z')
            else:
                ring = (f'M{pt(0, n)}L{pt(0, r)}A{f(r)},{f(r)} 0 0 {sw} {pt(r, 0)}L{pt(n, 0)}L{pt(n, ew)}L{pt(r, ew)}L{pt(ew, r)}L{pt(ew, n)}Z')
        else:
            body = f'M{pt(0, 0)}L{pt(n, 0)}L{pt(n, n)}L{pt(0, n)}Z'
            ring = f'M{pt(0, 0)}L{pt(n, 0)}L{pt(n, ew)}L{pt(ew, ew)}L{pt(ew, n)}L{pt(0, n)}Z'
        cell(f'{name}-{state}-{pos}', n, n, f'<path d="{body}" {col(fill, fa)}/><path d="{ring}" {col(edge, ea)}/>')


def flat_states(name, n, r, spec, ew=1):
    for state, (fill, fa, edge, ea) in spec.items():
        box_slices(name, state, n, r, fill, fa, edge, ea, ew)


W = '#ffffff'
CLEAR = ('#000000', 0.0)


def build_svg():
    del CELLS[:]
    _pos[:] = [0, 0, 0]
    ctl = (TINT_CARD, ALPHA_CARD * 0.8 / 0.82)       # control tint (0.64)
    # --- push buttons: control glass ---
    flat_states('button', 3, R_CTRL, {
        'normal': (*ctl, W, EDGE),
        'focused': ('#1a2434', 0.72, W, EDGE_HOVER),
        'pressed': ('#202c40', 0.76, W, EDGE_HOVER),
        'toggled': (ACCENT, SELECT_A + 0.10, ACCENT, 0.45),
    })
    flat_states('tbutton', 3, R_CTRL, {
        'normal': (W, 0.0, W, 0.0),
        'focused': (W, HOVER, W, EDGE),
        'pressed': (W, PRESS, W, EDGE_HOVER),
        'toggled': (ACCENT, SELECT_A, ACCENT, 0.35),
    })
    box_slices('focus', 'ring', 2, 2, W, 0.0, ACCENT, 1.0, ew=2)
    # --- inputs: inset fill, 1px hairline; focus = 2px accent ring ---
    box_slices('lineedit', 'normal', 3, R_CTRL, W, 0.04, W, SEAM)
    box_slices('lineedit', 'focused', 3, R_CTRL, W, 0.06, ACCENT, 1.0, ew=2)
    # --- list / menu items: translucent state fills, no edge ---
    flat_states('itemview', 3, R_CTRL, {
        'normal': (W, 0.0, W, 0.0),
        'focused': (W, HOVER, W, 0.0),
        'pressed': (W, PRESS, W, 0.0),
        'toggled': (ACCENT, SELECT_A, ACCENT, 0.0),
    })
    flat_states('menuitem', 3, R_CTRL, {
        'normal': (W, 0.0, W, 0.0),
        'focused': (W, HOVER, W, 0.0),
        'pressed': (W, PRESS, W, 0.0),
        'toggled': (ACCENT, SELECT_A, ACCENT, 0.0),
    })
    box_slices('menuitem', 'left-focused', 2, R_CTRL, W, HOVER, W, 0.0)
    box_slices('menuitem', 'right-focused', 2, R_CTRL, W, HOVER, W, 0.0)
    flat_states('menubaritem', 3, R_CTRL, {
        'normal': (W, 0.0, W, 0.0),
        'focused': (W, HOVER, W, 0.0),
        'pressed': (W, PRESS, W, 0.0),
        'toggled': (ACCENT, SELECT_A, ACCENT, 0.0),
    })
    # --- popup tier ---
    flat_states('menu', 5, R_CARD, {'normal': (TINT_POPUP, ALPHA_POPUP, W, EDGE)})
    flat_states('tooltip', 4, R_CARD, {'normal': (TINT_POPUP, ALPHA_POPUP, W, EDGE)})
    # --- card tier frames ---
    flat_states('group', 4, R_CARD, {'normal': (W, 0.0, W, EDGE)})
    flat_states('common', 4, R_CARD, {'normal': (W, 0.0, W, EDGE)})
    flat_states('tabframe', 4, R_CARD, {'normal': CLEAR + CLEAR})
    flat_states('floating-tab', 4, R_CTRL, {
        'normal': (W, 0.0, W, 0.0), 'focused': (W, HOVER, W, 0.0), 'toggled': (ACCENT, SELECT_A, ACCENT, 0.0)})
    flat_states('tab', 4, R_CTRL, {
        'normal': (W, 0.0, W, 0.0), 'focused': (W, HOVER, W, 0.0), 'toggled': (ACCENT, SELECT_A, ACCENT, 0.0)})
    # --- scrollbars ---
    flat_states('scrollbarslider', 2, 1.5, {
        'normal': (W, 0.26, W, 0.0), 'focused': (W, 0.40, W, 0.0), 'pressed': (W, 0.40, W, 0.0)})
    flat_states('scrollbargroove', 1, 0, {'normal': (W, 0.0, W, 0.0)})
    flat_states('ss', 6, 1.5, {'normal': (W, 0.26, W, 0.0)})
    # --- slider ---
    flat_states('slider', 3, 1.5, {'normal': (W, 0.16, W, 0.0), 'toggled': (ACCENT, 1.0, ACCENT, 0.0)})
    for state, (fill, a, edge) in {'normal': (ACCENT, 1.0, '#0e1420'), 'focused': (ACCENT_HOVER, 1.0, '#0e1420'),
                                   'pressed': (ACCENT_HOVER, 1.0, '#0e1420'), 'disabled': (PLACEHOLDER, 0.5, '#0e1420')}.items():
        cell(f'slidercursor-{state}', 16, 16,
             f'<rect x="3" y="3" width="10" height="10" rx="{R_CTRL}" {col(fill, a)}/>')
    # --- progress ---
    flat_states('progress', 3, R_CTRL, {'normal': (W, 0.04, W, 0.10)})
    flat_states('progress-pattern', 3, R_CTRL, {'normal': (ACCENT, 1.0, ACCENT, 0.0), 'disabled': (PLACEHOLDER, 0.5, PLACEHOLDER, 0.0)})
    # --- toolbar / titlebar / window ---
    flat_states('toolbar', 1, 0, {'normal': (W, 0.0, W, 0.0)})
    flat_states('titlebar', 1, 0, {'normal': (TINT_FRAME, ALPHA_FRAME, W, 0.0), 'focused': (TINT_FRAME, ALPHA_FRAME, W, 0.0)})
    cell('window-normal', 8, 8, f'<rect width="8" height="8" {col(TINT_FRAME, ALPHA_FRAME)}/>')
    cell('header-separator', 2, 8, f'<rect width="1" height="8" {col(W, SEAM)}/>')
    # --- checkbox / radio ---
    def check(state, checked, hover):
        fill, fa, edge, ea = ((ACCENT, 1.0, ACCENT, 1.0) if checked else (W, 0.04, W, EDGE_HOVER if hover else 0.16))
        body = f'<rect x="1" y="1" width="14" height="14" rx="{R_CTRL}" {col(fill, fa)}/>'
        if not checked:
            body += (f'<path fill-rule="evenodd" d="M1,{1 + R_CTRL}A{R_CTRL},{R_CTRL} 0 0 1 {1 + R_CTRL},1H{15 - R_CTRL}A{R_CTRL},{R_CTRL} 0 0 1 15,{1 + R_CTRL}'
                     f'V{15 - R_CTRL}A{R_CTRL},{R_CTRL} 0 0 1 {15 - R_CTRL},15H{1 + R_CTRL}A{R_CTRL},{R_CTRL} 0 0 1 1,{15 - R_CTRL}Z'
                     f'M2,{1 + R_CTRL}V{15 - R_CTRL}A{R_CTRL - 1},{R_CTRL - 1} 0 0 0 {1 + R_CTRL},14H{15 - R_CTRL}A{R_CTRL - 1},{R_CTRL - 1} 0 0 0 14,{15 - R_CTRL}'
                     f'V{1 + R_CTRL}A{R_CTRL - 1},{R_CTRL - 1} 0 0 0 {15 - R_CTRL},2H{1 + R_CTRL}A{R_CTRL - 1},{R_CTRL - 1} 0 0 0 2,{1 + R_CTRL}Z" {col(edge, ea)}/>')
        else:
            body += '<path d="M4.5,8.2L7,10.7L11.6,5.4" fill="none" stroke="#0e1420" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        cell(f'checkbox-{"checked-" if checked else ""}{state}', 16, 16, body)
    for st in ('normal', 'focused'):
        check(st, False, st == 'focused')
        check(st, True, st == 'focused')
    cell('checkbox-tristate-normal', 16, 16, f'<rect x="1" y="1" width="14" height="14" rx="{R_CTRL}" {col(ACCENT, 1.0)}/><rect x="4" y="7.2" width="8" height="1.8" rx=".9" fill="#0e1420"/>')
    cell('checkbox-tristate-focused', 16, 16, f'<rect x="1" y="1" width="14" height="14" rx="{R_CTRL}" {col(ACCENT_HOVER, 1.0)}/><rect x="4" y="7.2" width="8" height="1.8" rx=".9" fill="#0e1420"/>')

    def radio(state, checked, hover):
        ring = f'<circle cx="8" cy="8" r="7" {col(ACCENT if checked else W, 1.0 if checked else 0.04)}/>'
        if checked:
            ring += '<circle cx="8" cy="8" r="2.6" fill="#0e1420"/>'
        else:
            ring += f'<circle cx="8" cy="8" r="6.5" fill="none" stroke="#fff" stroke-opacity="{EDGE_HOVER if hover else 0.16}"/>'
        cell(f'radio-{"checked-" if checked else ""}{state}', 16, 16, ring)
    for st in ('normal', 'focused'):
        radio(st, False, st == 'focused')
        radio(st, True, st == 'focused')
    # --- arrows (chevrons) ---
    def chev(name, d, color):
        cell(name, 16, 16, f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>')
    shapes = {'down': 'M3,5.5L8,10.5L13,5.5', 'up': 'M3,10.5L8,5.5L13,10.5', 'left': 'M10.5,3L5.5,8L10.5,13', 'right': 'M5.5,3L10.5,8L5.5,13'}
    for d, p in shapes.items():
        chev(f'arrow-{d}-normal', p, TEXT_MUTED)
        chev(f'arrow-{d}-disabled', p, PLACEHOLDER)
        for state in ('focused', 'pressed', 'toggled'):
            chev(f'arrow-{d}-{state}', p, TEXT)
    chev('arrow-plus-normal', 'M8,4.5V11.5M4.5,8H11.5', TEXT_MUTED)
    chev('arrow-plus-pressed', 'M8,4.5V11.5M4.5,8H11.5', TEXT)
    chev('arrow-minus-normal', 'M4.5,8H11.5', TEXT_MUTED)
    chev('arrow-minus-pressed', 'M4.5,8H11.5', TEXT)
    # --- grips ---
    def dots(name, n, vertical=True, alpha=0.4):
        body = ''.join(f'<rect x="{1 if vertical else 1 + i * 4}" y="{1 + i * 4 if vertical else 1}" width="2" height="2" {col(W, alpha)}/>' for i in range(n))
        w, h = (4, 4 * n) if vertical else (4 * n, 4)
        cell(name, w, h, body)
    for s in ('normal', 'focused', 'pressed'):
        dots(f'grip-{s}', 3, False, 0.4 if s == 'normal' else 0.6)
        dots(f'splitter-grip-{s}', 3, True, 0.4 if s == 'normal' else 0.6)
    dots('toolbar-handle', 3, True)
    for s in ('normal', 'focused'):
        cell(f'resize-grip-{s}', 13, 13, ''.join(f'<rect x="{x}" y="{y}" width="2" height="2" {col(W, 0.4)}/>' for x, y in [(10, 10), (6, 10), (10, 6), (2, 10), (6, 6), (10, 2)]))
    cell('tab-tear', 4, 16, f'<rect x="1" width="1.5" height="16" {col(W, 0.4)}/>')
    cell('splitter-normal', 8, 8, f'<rect width="8" height="8" {col(W, 0.0)}/>')
    # --- dial (kept simple) ---
    cell('dial', 48, 48, f'<circle cx="24" cy="24" r="22" {col(W, 0.06)}/><circle cx="24" cy="24" r="21.5" fill="none" stroke="#fff" stroke-opacity="{EDGE}"/>')
    cell('dial-handle', 48, 48, f'<circle cx="24" cy="9" r="3" {col(ACCENT, 1.0)}/>')
    cell('dial-notches', 48, 48, '')
    h = _pos[1] + _pos[2] + 8
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="{SHEET_W}" height="{h}" viewBox="0 0 {SHEET_W} {h}">\n'
            + '\n'.join(CELLS) + '\n</svg>\n')


KVCONFIG = f"""[%General]
author=Frostline
comment=Frostline glass design language
x11drag=all
alt_mnemonic=true
left_tabs=false
attach_active_tab=false
group_toolbar_buttons=false
spread_progressbar=true
composite=true
translucent_windows=true
blurring=true
popup_blurring=true
menu_shadow_depth=0
tooltip_shadow_depth=0
spread_menuitems=true
splitter_width=7
scroll_width=8
scroll_min_extent=50
scroll_arrows=false
combo_as_lineedit=true
inline_spin_indicators=true
slider_width=4
slider_handle_width=16
slider_handle_length=16
check_size=16
toolbar_icon_size={ICON}
animate_states=true
transient_groove=false
transient_scrollbar=true
progressbar_thickness=6
button_contents_shift=false
iconless_pushbutton=false
vertical_spin_indicators=false
layout_margin={CARD_PAD_X}
layout_spacing={GAP}
submenu_overlap=0
tree_branch_line=true

[GeneralColors]
window.color={TINT_FRAME}
base.color={TINT_CARD}40
alt.base.color={SURFACE_RAISED}55
button.color={SURFACE_RAISED}
light.color={SURFACE_OVERLAY}
mid.light.color={SURFACE_RAISED}
dark.color={CODE_BG}
mid.color={SURFACE}
highlight.color={SELECTED_ROW}
inactive.highlight.color={SELECTED_ROW}
text.color={TEXT}
window.text.color={TEXT}
button.text.color={TEXT}
disabled.text.color={PLACEHOLDER}
tooltip.base.color={TINT_POPUP}
tooltip.text.color={TEXT}
highlight.text.color={TEXT}
link.color={ACCENT}
link.visited.color={ACCENT_HOVER}

[Hacks]
transparent_dolphin_view=true
transparent_ktitle_label=true
respect_darkness=true
kinetic_scrolling=false
force_size_grip=false
middle_click_scroll=false

[Focus]
frame=true
frame.element=focus-ring
frame.top=2
frame.bottom=2
frame.left=2
frame.right=2

[PanelButtonCommand]
frame=true
frame.element=button
frame.top=3
frame.bottom=3
frame.left=3
frame.right=3
interior=true
interior.element=button
indicator.size=14
indicator.element=arrow
text.normal.color={TEXT}
text.focus.color={TEXT}
text.press.color={TEXT}
text.toggle.color={TEXT}
text.shadow=0
text.margin=1
text.iconspacing={GAP_SM}
text.margin.top=2
text.margin.bottom=2
text.margin.left={CONTROL_PAD_X - 3}
text.margin.right={CONTROL_PAD_X - 3}

[PanelButtonTool]
inherits=PanelButtonCommand
interior.element=tbutton
frame.element=tbutton
text.margin.left=3
text.margin.right=3

[Dock]
inherits=PanelButtonCommand
frame=true
interior=true

[DockTitle]
inherits=PanelButtonCommand
frame=false
interior=false
text.bold=true

[IndicatorSpinBox]
inherits=PanelButtonCommand
indicator.element=arrow
frame.element=tbutton
interior.element=tbutton
frame.top=3
frame.bottom=3
frame.left=3
frame.right=3
indicator.size=12

[RadioButton]
inherits=PanelButtonCommand
frame=false
interior.element=radio

[CheckBox]
inherits=PanelButtonCommand
frame=false
interior.element=checkbox

[GenericFrame]
inherits=PanelButtonCommand
frame=true
interior=false
frame.element=common
interior.element=common
frame.top=4
frame.bottom=4
frame.left=4
frame.right=4

[LineEdit]
inherits=PanelButtonCommand
frame.element=lineedit
interior.element=lineedit
text.margin.top=3
text.margin.bottom=3
text.margin.left={CONTROL_PAD_X - 3}
text.margin.right={CONTROL_PAD_X - 3}

[DropDownButton]
inherits=PanelButtonCommand
indicator.element=arrow-down

[IndicatorArrow]
indicator.element=arrow
indicator.size=14

[ToolboxTab]
inherits=PanelButtonCommand

[Tab]
inherits=PanelButtonCommand
interior.element=tab
frame.element=tab
indicator.element=tab
frame.top=4
frame.bottom=4
frame.left=4
frame.right=4
text.margin.left=6
text.margin.right=6
text.margin.top=1
text.margin.bottom=1
text.press.color={TEXT}
text.toggle.color={TEXT}
text.normal.color={TEXT_MUTED}

[TabFrame]
inherits=PanelButtonCommand
frame.element=tabframe
interior=false
frame.top=4
frame.bottom=4
frame.left=4
frame.right=4

[TreeExpander]
inherits=PanelButtonCommand
frame=false
interior=false
indicator.size=14

[HeaderSection]
inherits=PanelButtonCommand
frame.element=tbutton
interior.element=tbutton
frame.top=3
frame.bottom=3
frame.left=3
frame.right=3
text.margin.top=2
text.margin.bottom=2
text.margin.left={CONTROL_PAD_X - 3}
text.margin.right={CONTROL_PAD_X - 3}

[SizeGrip]
inherits=PanelButtonCommand
frame=false
interior=false
indicator.element=resize-grip
indicator.size=13

[Toolbar]
inherits=PanelButtonCommand
indicator.element=toolbar
indicator.size=5
text.margin=0
frame.element=toolbar
interior=false

[Slider]
inherits=PanelButtonCommand
frame.element=slider
interior.element=slider
frame.top=3
frame.bottom=3
frame.left=3
frame.right=3

[SliderCursor]
inherits=PanelButtonCommand
frame=false
interior.element=slidercursor

[Progressbar]
inherits=PanelButtonCommand
frame.element=progress
interior.element=progress
frame.top=3
frame.bottom=3
frame.left=3
frame.right=3
text.margin=0
text.focus.color={TEXT}
text.press.color={TEXT}
text.toggle.color={TEXT}
text.bold=false

[ProgressbarContents]
inherits=PanelButtonCommand
frame=true
frame.element=progress-pattern
interior.element=progress-pattern
frame.top=3
frame.bottom=3
frame.left=3
frame.right=3

[ItemView]
inherits=PanelButtonCommand
text.margin=1
text.margin.top={ITEM_PAD_Y - 1}
text.margin.bottom={ITEM_PAD_Y - 1}
min_height={ITEM_H}
text.margin.left={ITEM_PAD_X - 3}
text.margin.right={ITEM_PAD_X - 3}
frame.element=itemview
interior.element=itemview
frame.top=1
frame.bottom=1
frame.left=3
frame.right=3
text.toggle.color={TEXT}

[Splitter]
inherits=PanelButtonCommand
interior.element=splitter
frame.element=splitter
frame.top=0
frame.bottom=0
frame.left=1
frame.right=1
indicator.element=splitter-grip
indicator.size=16

[Scrollbar]
inherits=PanelButtonCommand
indicator.size=14

[ScrollbarSlider]
inherits=PanelButtonCommand
frame.element=scrollbarslider
interior.element=scrollbarslider
frame.top=2
frame.bottom=2
frame.left=2
frame.right=2
indicator.element=grip
indicator.size=13

[ScrollbarTransientSlider]
frame=true
frame.element=ss
interior=false
frame.top=6
frame.bottom=6
frame.left=6
frame.right=6

[ScrollbarGroove]
inherits=PanelButtonCommand
interior.element=scrollbargroove
frame.element=scrollbargroove
frame.top=0
frame.bottom=0
frame.left=4
frame.right=4

[MenuItem]
inherits=PanelButtonCommand
frame=true
frame.element=menuitem
interior.element=menuitem
indicator.element=menuitem
text.focus.color={TEXT}
text.margin.top=3
text.margin.bottom=3
text.margin.left={ITEM_PAD_X - 2}
text.margin.right={ITEM_PAD_X - 2}
frame.top=2
frame.bottom=2
frame.left=2
frame.right=2

[MenuBarItem]
inherits=PanelButtonCommand
interior.element=menubaritem
frame.element=menubaritem
frame.top=2
frame.bottom=2
frame.left=2
frame.right=2
text.margin.top=3
text.margin.bottom=3
text.margin.left=6
text.margin.right=6

[TitleBar]
inherits=PanelButtonCommand
frame=false
interior.element=titlebar
indicator.size=12
indicator.element=mdi
text.normal.color={TEXT_MUTED}
text.focus.color={TEXT}
text.bold=false

[ComboBox]
inherits=PanelButtonCommand
text.margin.top=3
text.margin.bottom=3

[Menu]
inherits=PanelButtonCommand
frame.top={POPUP_BORDER + POPUP_PAD}
frame.bottom={POPUP_BORDER + POPUP_PAD}
frame.left={POPUP_BORDER + POPUP_PAD}
frame.right={POPUP_BORDER + POPUP_PAD}
frame.element=menu
interior.element=menu

[GroupBox]
inherits=GenericFrame
frame=true
frame.element=group
text.shadow=0
text.margin=0
frame.top=4
frame.bottom=4
frame.left=4
frame.right=4

[TabBarFrame]
inherits=GenericFrame
frame=false
interior=false
text.shadow=0

[ToolTip]
inherits=GenericFrame
frame.top=4
frame.bottom=4
frame.left=4
frame.right=4
interior=true
text.shadow=0
text.margin=0
interior.element=tooltip
frame.element=tooltip

[StatusBar]
inherits=GenericFrame
frame=false
interior=false

[Window]
interior=true
interior.element=window
"""


def build():
    write(os.path.join(OUT, 'Frostline.svg'), build_svg())
    write(os.path.join(OUT, 'Frostline.kvconfig'), KVCONFIG)


if __name__ == '__main__':
    build()
