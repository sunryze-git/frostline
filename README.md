<div align="center">

<img src="docs/img/hero.svg" alt="Frostline: a dark glass theme for T3 Code and KDE Plasma, over a pixel-art snowy sunset." width="100%">

**[Website](https://sunryze-git.github.io/frostline/)** · **[Design guidelines](docs/design-guidelines.md)** · **[Design language](frostline-design-language.md)** · **[KDE setup](docs/kde.md)**

</div>

Frostline is a dark glass design language: translucent blue-black panels with real backdrop blur, floating over a fixed pixel-art snowy sunset. It started as a theme for T3 Code and was ported to KDE Plasma so the whole desktop looks the same. The cold, blue-grey interface sits against a warm sunset, and ice blue `#7fb4d8` is the only saturated UI color.

## Install

**T3 Code.** Copy [`t3/frostline.json`](t3/frostline.json) and [`t3/frostline.png`](t3/frostline.png) into `~/.t3/userdata/themes/`, then select Frostline in settings.

**KDE Plasma.** Run the generators in [`build/`](build/). The steps, install locations and limits are in [docs/kde.md](docs/kde.md).

## Palette

<img src="docs/img/palette.svg" alt="Frostline palette: accent #7fb4d8, text #e8ecf2, canvas #141824, chrome #10131c, surface #161b26, glass tints #0c101a, #0e141e and #121622, border #7d889f, code #0a0c12, and error, warning and success colors." width="100%">

Every color is a named role. If a state needs a color, it uses one of these. The full table with usage is in the [design language](frostline-design-language.md#palette).

## Glass tiers

<img src="docs/img/tiers.svg" alt="The five Frostline surface tiers over the blurred wallpaper: frame, card, control, popup and inset, each with its tint, alpha, edge and radius." width="100%">

All blurred tiers use `blur(22px) saturate(1.35)`, a 1px edge and an inset top highlight. There are no outer shadows. A surface nested inside glass is an inset: a fill and an edge, no blur.

## States and shape

<img src="docs/img/states.svg" alt="Frostline states: hover 8% white, pressed 13% white, selected 20% ice blue, selected and hovered 26% ice blue, disabled transparent, a 2px ice-blue focus ring, and the four severity alerts." width="100%">

One state policy applies to every list item. Radii come from a closed scale: 0 for frames, 4px for cards, 3px for controls, 2px for the smallest parts.

## Rules in one list

1. Glass, not flat. Every surface is a translucent tint over blurred wallpaper.
2. One blur per stack. Nested surfaces get no blur.
3. No outer drop shadows.
4. Strong dividers between frame regions, faint seams inside one surface.
5. Hover, press and selection are translucent overlays.
6. Keyboard focus is a solid 2px ice-blue ring.
7. Body text keeps 4.5:1 contrast over the brightest wallpaper spot. Glass may get more solid, never thinner.
8. A rule applies to a whole class of surface. No one-off patches.

The reasoning, the T3 Code and KDE implementations, and a review checklist are in [docs/design-guidelines.md](docs/design-guidelines.md).

## Repository

| Path | Contents |
| --- | --- |
| `t3/` | The built T3 Code theme and its wallpaper |
| `build/` | KDE generators, `tokens.py`, and `build_repo_art.py` for the images in this README |
| `docs/` | Design guidelines, KDE setup, plans, and the [GitHub Pages site](https://sunryze-git.github.io/frostline/) |
| `frostline-design-language.md` | The spec: palette, tiers, states, type, wallpaper |

The images above are generated, not drawn. Each one embeds the wallpaper and its own font subsets, and draws the glass the way the theme defines it. Regenerate them with `python3 -I build/build_repo_art.py`.
