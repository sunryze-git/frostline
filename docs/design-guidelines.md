# Frostline design guidelines

Frostline is a dark glass theme: translucent blue-black panels with real backdrop blur, floating over a fixed pixel-art snowy sunset. It was designed for T3 Code first. The KDE port exists to make the rest of the desktop look identical to it.

This document is the working guide: what the theme is, the rules that must not be broken, how each target implements them, and how to check a change. The values themselves live in [frostline-design-language.md](../frostline-design-language.md) (the spec) and in `build/tokens.py` (the KDE copy of the same numbers). When this guide and the spec disagree, the spec wins and this guide has a bug.

## 1. Intent

- **Cold chrome over a warm scene.** The wallpaper is amber, magenta and violet. Every UI surface is blue-grey. The ice-blue accent `#7fb4d8` is the only saturated UI color, so it reads as the one thing that means "selected, focused, active".
- **Glass, not flat.** A surface is a tint laid over a blurred wallpaper. An opaque panel is a defect.
- **Identical everywhere.** The owner's standard for the KDE port is that it looks the same as T3 Code, including margins and spacing, not just colors. A rule applies to a whole class of surface. Patching one spot is not an accepted fix.
- **Quiet, precise, small.** Flat 3px and 4px corners, hairline edges, no shadows, no decoration that doesn't carry state.

## 2. Rules

These come from the design language and from corrections made while porting. Treat them as hard constraints.

1. Every surface is a translucent tint over blurred wallpaper. Nothing is opaque except the terminal in T3 Code (the terminal drops alpha, so it stays solid `#0a0c12`) and data fills (chart bars, meters, swatches).
2. One blur per stack. A surface nested inside glass gets a fill and an edge but no blur (the "inset" tier). Glass on glass only blurs glass.
3. No outer drop shadows, anywhere. Depth comes from the blur, a 1px edge and an inset top highlight `inset 0 1px 0 rgba(255,255,255,.08)`.
4. Strong dividers (`.40` white) between frame regions. Faint seams (`.10` white) inside one surface.
5. Radius scale is closed: frames 0, cards 4px, controls 3px, switch thumb and smallest elements 2px. No other values.
6. Hover, press and selection are translucent tinted overlays. Never opaque blocks.
7. Selection must be distinguishable from hover without raising the tint everywhere. KDE adds a narrow ice-blue marker on the selected row for this.
8. Text with no glass behind it gets a dark glow so it stays legible on the wallpaper.
9. Body text stays at 4.5:1 or better over the brightest wallpaper spot. The default glass opacity (80%) is a floor. A user setting may make glass more solid, never thinner.
10. Keyboard focus is a solid 2px `#7fb4d8` ring on every focusable control.
11. Severity colors survive on glass. Alerts keep a tinted fill and a colored border.
12. Layout and spacing are measured, not eyeballed. Use the values in section 6.

## 3. Color

Roles, from the T3 theme (`t3/frostline.json`) and `build/tokens.py`. Full table with values is in the spec.

| Group | Roles |
| --- | --- |
| Accent | `#7fb4d8`, hover `#9cc6e3`, text-on-accent `#0e1420` |
| Text | primary `#e8ecf2`, muted `#cdd4df`, placeholder `#a5aebd`, muted icon `#a6afbe` |
| Base surfaces | canvas `#141824`, chrome `#10131c`, surface `#161b26`, raised `#1c2230`, overlay `#1a2030` |
| Glass tints | frame `#0c101a`, card `#0e141e`, popup `#121622` |
| Border | strong `#7d889f` |
| Code and terminal | background `#0a0c12`, code blocks `rgba(5,7,11,.80)`, terminal foreground `#dfe5ee` |
| Error | `#ec9494`, text `#f4a3a3`, surface `#3a2228` |
| Warning | `#ecc684`, text `#f8dfae`, surface `#3a3122` |
| Success | `#8fd0a9`, text `#9fd9b5`, surface `#1f3329` |

Do not introduce a new hue. If a state needs a color, use one of the severity roles or the accent. Search-match highlight `#f2b27a` on `#1a1208` is the only warm UI color.

## 4. Glass and surfaces

All glass uses `blur(22px) saturate(1.35)` in T3 Code. Tint alpha is 80% at the default glass setting, scaled per tier.

| Tier | Use | Tint and strength | Edge | Radius |
| --- | --- | --- | --- | --- |
| Frame | sidebar, header, right panel, terminal drawer, workspace pages | `#0c101a`, 100% | one 1px divider at `.40` white, on the side facing content | 0 |
| Card | message cards, composer, alerts, plan cards | `#0e141e`, 82% of frame | 1px `.16` white | 4px |
| Control | pills, small floating buttons | `#0e141e`, 80% of frame | 1px `.16` white | 3px |
| Popup | menus, dialogs, popovers, tooltips, toasts, command palette | `#121622`, 92% of frame | 1px `.16` white | 4px |
| Inset | settings groups, inputs, selects (anything inside glass) | `rgba(255,255,255,.04)` | 1px `.10` white, no blur | same as the class it replaces (cards 4px) |

Edges: hairline `.16` white, `.26` on hover. Control hover tint `#1a2434`, pressed `#202c40`.

## 5. States

One policy for every list item (menus, selects, comboboxes, command palette, tree and list rows):

| State | Fill |
| --- | --- |
| Hover | `rgba(255,255,255,.08)` |
| Pressed | `rgba(255,255,255,.13)` |
| Selected | `rgba(127,180,216,.20)` |
| Selected, hovered | `rgba(127,180,216,.26)` |
| Sidebar row hover, active | `.06`, `.09` white |
| Disabled | transparent |
| Focus | 2px solid `#7fb4d8`, inset |

## 6. Spacing and type

Measured from T3's computed styles at 96 dpi.

- Fonts: IBM Plex Sans for UI, Maple Mono NF for code and terminals. Body 14px (10.5pt, line height 20), secondary 12px (9pt, line height 16).
- Standard controls, menu rows, inputs, tree and list rows: 28px. Compact buttons: 24px. Icon button 28px, icon 16px.
- Control horizontal padding 9px inside a 1px border. Gaps 8px, icon gap 6px, tight gap 4px.
- Card padding 12px vertical, 16px horizontal. Status pills 4px by 12px.
- Popup list: 1px border, 4px padding. Items 28px tall, 8px by 4px padding.
- Standalone header 52px with 20px side padding. Sidebar 256px wide with 8px padding. Sidebar rows 8px by 10px.
- Switch 30 by 18px, 2px padding, 14px thumb, 3px track corners, thumb in text color, no shadow.

## 7. Wallpaper

A 320x180 pixel-art scene, drawn with a fixed seed, scaled to cover with nearest-neighbor and fixed in place.

- Sky: ten-band dithered gradient from `#15123a` at the top through violet, magenta and coral to `#ffe3a0` at the horizon.
- Sun near (232, 108) with a `#ffd98a` glow. Stars in the upper third.
- Layers back to front: far mountains, lavender hills with small pines, snowy ground, a log cabin with a lit window and chimney smoke, dark foreground pines, falling snow.
- Scaling must be an integer factor so pixels stay square. 320x180 divides evenly into 2560x1440 (8x) and 3840x2160 (12x). Never resample with smoothing.
- In T3, a `rgba(14,18,24,.16)` overlay sits behind the conversation area only.

## 8. Implementation: T3 Code

The theme is one JSON file, `t3/frostline.json`, plus a background image, `t3/frostline.png`. Both go in `~/.t3/userdata/themes/`.

**File shape.** `name`, `appearance` (`dark`), `canvas`, `accent`, a `colors` object holding every role listed in section 3, and a `css` string of about 44 KB that holds all structural rules.

**How the CSS works.**
- It is wrapped in `@layer theme` and every declaration is `!important`, so it wins over the app's own utility classes.
- Tokens are set on `:root` and on the sidebar: radius variables (`--radius` 4px, `--control-radius` 3px, `--radius-xs` 2px), `--glass-blur: 22px`, `--glass-saturation: 1.35`, the state fills from section 5, scrollbar thumbs (`.26` and `.40` white) and diff colors.
- Shadow utilities are zeroed globally (`--tw-shadow`, `--tw-inset-shadow`, `--tw-drop-shadow`). Only the dialog, sheet and composer surfaces get back the inset top highlight.
- The wallpaper is applied to `html, body` as `var(--theme-background-image)` with `cover`, `fixed`, `image-rendering: pixelated`. Children reset to `image-rendering: auto` so text and images are not pixelated.
- The app's own backgrounds on wrappers, columns, timelines, message rows and the composer are cleared to transparent with a zero-specificity `:where()` list. Glass is then added back deliberately per surface.
- Each frame surface (sidebar, header, terminal drawer, right panel) sets `background: color-mix(in srgb, #0c101a clamp(80%, var(--glass-opacity), 96%), transparent)` with the blur, a 1px `.40` white divider on one side only, radius 0 and the inset highlight. The `clamp` is how rule 9 is enforced: the user's glass slider can raise opacity to 96% but never drops below 80%.
- Containers that cannot hold a backdrop (masks, view transitions, size containers) get their glass in a `::before` layer at `z-index: -1`, and their own background is transparent. Masks on scroll fades are removed and `view-transition-name` is forced to `none`, because either one creates a backdrop root and kills the blur.
- Nested cards inside a glass frame (for example `.bg-card` in the PR and issue lists) use the inset tier: `.04` white fill, `.10` white edge, 4px radius, `backdrop-filter: none`.
- Popups (menus, selects, popovers, tooltips, toasts, dialogs, command palette) share one rule set so every popup is the same tier.
- Active and selected tabs use the selected fill `rgba(127,180,216,.20)`, hovered `.26`.
- The terminal stays solid `#0a0c12` because T3 drops terminal alpha.

**Changing the theme.** Edit the source spec, rebuild the JSON, copy it to the themes directory. Never hand-edit the built JSON for one surface. Add a rule for the whole class of surface. The generator source (`frostline-src/build.py`) is not in this repository yet.

## 9. Implementation: KDE

Everything is generated from `build/tokens.py` so no number is typed twice.

| Layer | Generator | Notes |
| --- | --- | --- |
| Color scheme, Konsole scheme, wallpaper | `build_colors.py` | `Frostline.colors`. Wallpaper is the T3 PNG scaled by an integer factor with no resampling. |
| Plasma theme | `build_plasma.py` | Panel, popups, tooltips, widget cards, task buttons. Panel margin 8, popups 5, cards 13 by 17, tooltips 5 by 9, task buttons 6. |
| Qt widget style | `build_kvantum.py` | Kvantum SVG and `.kvconfig`. 28px controls, 16px outer layout margin, 8px gaps, translucent list and tree panes, 2px ice-blue focus ring. |
| GTK 3 and 4 | `build_gtk.py` | `gtk.css`. 28px buttons, entries and rows, 30 by 18px switches. libadwaita colors stay managed by KDE's color sync. |
| Cursor | `build_cursor.py` | Recolored Catppuccin Volantes geometry and hotspots. License files ship with it. |
| System | `build_system.py` | Global theme package, splash, Konsole profile, kdeglobals and KWin settings. |
| Login | `install_login.py` | Greeter assets and config. Needs root. |

**Window chrome.** Klassy provides the decoration. A window with its own toolbar (Dolphin, for example) gets a compact titlebar, about 32px, 12px side padding, title left-aligned, using the same glass tint and opacity as the toolbar and no separator line, so titlebar and toolbar read as one surface. The 52px header only applies to a standalone header. A 52px titlebar above a toolbar produces two stacked bands and was rejected.

**Blur.** Better Blur DX at strength 8, saturation 135%, noise 0. The default was 150% saturation with grain, which made the panel read purple. KWin has no pixel radius setting, so strength approximates T3's 22px by measurement, not by value. Windows that must blur are listed by rule. Spectacle's editor is included. Its capture overlay is deliberately excluded so the screenshot stays sharp.

**Taskbar indicators.** Closed: no indicator. Running: ice-blue underline. Minimized: thin muted underline. Active: bright underline and a filled background. An earlier version made running and minimized fully transparent, so open apps were indistinguishable from launchers.

**Terminal.** Konsole is glass here, tinted `#0a0c12` at 80% (alpha 204), unlike T3 where the terminal is solid. This is a deliberate adaptation: KDE can composite terminal alpha, so it follows rule 1.

**Selection.** List, tree and menu rows use the selected tint plus a narrow (2px) ice-blue marker, so selected differs from hovered.

**Login screen.** Plasma Login Manager, not SDDM. The greeter runs as its own user, so it reads system copies under `/usr/local/share` and its config under `/var/lib/plasmalogin/.config`. The installer only touches appearance keys, never authentication or session settings, and keeps `*.pre-frostline` copies of originals.

## 10. Known limits

- Qt Quick apps, apps with their own chrome (Electron, Firefox, Discord) and sandboxed apps can ignore the widget theme.
- The compositor blurs whatever is behind a window. T3's wallpaper is fixed, so a KDE window over another window looks different.
- The floating Plasma panel keeps rounded corners.
- KWin blur strength is not a CSS pixel value. Equivalence is visual.
- GTK popup painting was verified by selector and installed file, not by screenshot. The live greeter still needs a visual check at the next login.

## 11. Porting to a new surface or toolkit

1. Classify the surface: frame, card, control, popup or inset. Use that tier's tint, edge and radius. Do not invent a variant.
2. Check whether it sits on glass already. If so it is inset and gets no blur.
3. Use the state table in section 5 unchanged.
4. Use the section 6 sizes. If the toolkit cannot hit them, measure what it does produce and record the difference in this file under limits.
5. Confirm no opaque fill, no outer shadow and no radius outside the scale.
6. Confirm the wallpaper shows through the blur. If a transform, mask or container kills the backdrop, move the glass to a separate layer.
7. Measure, don't judge by eye: control heights, alpha, radius, focus ring width, contrast over the brightest wallpaper spot.

## 12. Review checklist

- [ ] Every surface is translucent over visible blur, except terminal and data fills.
- [ ] No outer shadows. Only the inset top highlight.
- [ ] Radii are one of 0, 2, 3, 4px.
- [ ] Frame dividers `.40`, card edges `.16`, seams `.10`.
- [ ] Hover, pressed and selected use the section 5 fills, selected distinguishable from hover.
- [ ] 2px ice-blue focus ring on every focusable control.
- [ ] 28px standard controls, 24px compact, 9px control padding.
- [ ] IBM Plex Sans and Maple Mono NF, 14px and 12px.
- [ ] Contrast 4.5:1 over the brightest wallpaper spot.
- [ ] Wallpaper scaled by an integer factor, no smoothing.
- [ ] Accent is the only saturated UI color.
- [ ] The change applies to a class of surface, not one spot.
