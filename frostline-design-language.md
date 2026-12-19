# Frostline design language

Frostline is a glass design language: translucent dark panels with real backdrop blur, floating over a pixel-art snowy sunset. It was built for T3 Code and is the visual reference for the rest of the desktop.

Sources, in the T3 Code theme directory (`~/.t3/userdata/themes/`):
- `frostline-src/build.py`: the structured spec (tokens, reset, surfaces, components, normalisation). Authoritative for every value below.
- `frostline.json`: the built T3 theme (color roles plus about 44 KB of CSS).
- `frostline-src/wallpaper.py` and `frostline.png`: the 320x180 pixel-art wallpaper.

## Principles

1. Glass, not flat. Every surface is a translucent tint over a blurred wallpaper (Windows Aero feel). Flat opaque panels are a defect.
2. One blur per stack. Glass nested inside glass only blurs glass, so nested surfaces get a fill and an edge but no blur ("inset").
3. No outer drop shadows anywhere. Depth comes from the blur, a 1px edge, and a top highlight.
4. Strong dividers between frame regions, faint seams inside one surface.
5. Small, flat radius scale: 4px for cards and frames' children, 3px for controls, 0 for frames.
6. Translucent states. Hover, press and selection are tinted overlays, never opaque blocks.
7. Pixel-exact alignment and 100% consistency. No "patch one spot" fixes: a rule applies to a whole class of surface.
8. Text that sits directly on the wallpaper (no glass behind it) gets a dark glow so it stays readable.
9. Contrast: body text stays at 4.5:1 or better over the brightest wallpaper spot. Glass opacity may only get more solid than the default, never thinner.

## Palette

| Role | Value |
| --- | --- |
| Accent (ice blue) | `#7fb4d8` |
| Accent hover | `#9cc6e3` |
| Accent foreground (text on accent) | `#0e1420` |
| Text | `#e8ecf2` |
| Text muted | `#cdd4df` |
| Placeholder | `#a5aebd` |
| Icon muted | `#a6afbe` |
| Canvas | `#141824` |
| Chrome / sidebar | `#10131c` |
| Surface | `#161b26` |
| Surface raised | `#1c2230` |
| Surface overlay | `#1a2030` |
| Border (strong) | `#7d889f` |
| Code / terminal background | `#0a0c12` (code blocks use `rgba(5,7,11,.80)`) |
| Error | `#ec9494` (foreground `#f4a3a3`, surface `#3a2228`) |
| Warning | `#ecc684` (foreground `#f8dfae`, surface `#3a3122`) |
| Success / update | `#8fd0a9` (foreground `#9fd9b5`, surface `#1f3329`) |
| Search match active | `#f2b27a` on `#1a1208` |
| Diff added / removed text | `#a3dcb4` / `#f4a4a4` |

The wallpaper is warm (sunset amber, magenta, violet); the UI chrome is cold (blue-grey). The accent is the only saturated UI color.

## Glass tiers

All tiers use `backdrop-filter: blur(22px) saturate(1.35)`, an inset top highlight `inset 0 1px 0 rgba(255,255,255,.08)`, and no outer shadow.

| Tier | Used for | Tint (at default 80% glass) | Edge |
| --- | --- | --- | --- |
| Frame | sidebar, header, right panel, terminal drawer, workspace pages | `#0c101a` | one 1px divider at `rgba(255,255,255,.40)` on the side that faces content; radius 0 |
| Card | message cards, composer, alerts, thread details, plan cards | `#0e141e` at 82% of frame strength | 1px `rgba(255,255,255,.16)`; radius 4px |
| Control | pills, message action buttons, small floating buttons | `#0e141e` at 80% of frame strength | 1px `rgba(255,255,255,.16)`; radius 3px |
| Popup | menus, dialogs, popovers, tooltips, toasts, command palette | `#121622` at 92% of frame strength | 1px `rgba(255,255,255,.16)`; radius 4px |
| Inset | a surface nested inside glass (settings groups, inputs, selects) | `rgba(255,255,255,.04)` | 1px `rgba(255,255,255,.10)`; no blur |

Hover on a control: tint `#1a2434`, edge `rgba(255,255,255,.26)`. Pressed: tint `#202c40`.

Edges and seams:
- Hairline around glass: `rgba(255,255,255,.16)`; on hover `.26`.
- Divider between frame regions: `rgba(255,255,255,.40)`.
- Seam inside one glass surface (for example in the composer): `rgba(255,255,255,.10)`.

## States

| State | Fill |
| --- | --- |
| Hover | `rgba(255,255,255,.08)` |
| Pressed | `rgba(255,255,255,.13)` |
| Selected | `rgba(127,180,216,.20)` |
| Selected + hover | `rgba(127,180,216,.26)` |
| Sidebar row hover / active | `rgba(255,255,255,.06)` / `.09` |
| Disabled | transparent |
| Keyboard focus | `2px solid #7fb4d8` outline, inset (glass owns the box-shadow) |

One state policy applies to every list item: menus, selects, comboboxes, command palette.

## Shape and spacing

- Radius scale: frames 0, cards 4px, controls 3px, switch thumb 2px, smallest 2px. Nothing else.
- Card text padding: 12px vertical, 16px horizontal (plus the 1px edge, so text starts 17px from the card edge).
- Status pills: padding 4px 12px, fit-content width, 3px radius, on the shared content column.
- Switches: 3px track corners, thumb in text color, no shadow.

## Typography

- UI font: IBM Plex Sans. Mono font: Maple Mono NF. (Recorded in the memory note, set in T3's own font settings, not in `build.py`.)
- Text `#e8ecf2`, secondary `#cdd4df`.
- Text with no glass behind it: `text-shadow: 0 1px 2px rgba(6,8,16,.8), 0 0 14px rgba(6,8,16,.65)`.
- Message actions and timestamps on the wallpaper: `text-shadow: 0 1px 3px rgba(0,0,0,.95), 0 0 8px rgba(0,0,0,.7)`.

## Wallpaper

A 320x180 pixel-art scene, scaled to cover with `image-rendering: pixelated`, fixed. Generated by `wallpaper.py` with a fixed seed.
- Sky: ten-band dither from `#15123a` (top) through violet, magenta and coral to `#ffe3a0` at the horizon.
- Sun at about (232, 108) with a `#ffd98a` glow; stars in the upper third.
- Layers: far mountains, lavender hills with small pines, a snowy ground, a log cabin with a lit window and chimney smoke, dark foreground pines, falling snow.
- Overlay behind the conversation: `rgba(14,18,24,.16)`.

## Behaviors that matter when porting

- Blur must show real wallpaper. Anything that creates a backdrop root (masks, view transitions, size containers) kills it, so glass on those goes in a `::before` layer.
- Terminals cannot be translucent in T3 (alpha is dropped), so the terminal stays solid `#0a0c12`.
- Colored data fills (chart bars, meters, swatches) must never be cleared by a "make transparent" rule.
- Severity colors survive on glass: alerts keep a tinted fill and a colored border (error `rgba(244,163,163,.42)`, warning `rgba(248,223,174,.40)`, success `rgba(163,220,180,.40)`, info `rgba(127,180,216,.45)`).
- Verify by measurement (radius scale, solid fills, shadows, double outlines, contrast, alignment), not by eye. T3 has `audit.js` for this; a KDE equivalent is a checklist in the plan.

## Desktop spacing and glass

At 96 dpi, use IBM Plex Sans 10.5pt for 14px text and 9pt for 12px secondary text. Standard controls and menu rows target 28px, compact controls 24px. Use 9px horizontal control padding inside a 1px border, 8px gaps, 6px icon gaps and 4px tight gaps. Cards use 12px vertical and 16px horizontal padding. Popup contents have 4px padding inside the edge.

A standalone header targets 52px with 20px side padding. Where a window already has a toolbar, use a compact native titlebar with the same glass tint as the toolbar. Keep titlebar and toolbar continuous. Use a 2px ice-blue keyboard focus ring and a 30 by 18px switch with a 14px thumb.

Kvantum uses 16px outer layout margins and 8px gaps. Inset views layer a 25% card tint on the 80% frame, leaving roughly 15% of the backdrop visible. Better Blur DX uses 135% saturation with grain disabled.
