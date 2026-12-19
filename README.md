# Frostline

A dark, frosted-glass theme. It ships for T3 Code (`t3/`) and KDE Plasma (`build/` generates it), and the design language in [frostline-design-language.md](frostline-design-language.md) is shared by both.

Full write-up and rules: [docs/design-guidelines.md](docs/design-guidelines.md).

## T3 Code
`t3/frostline.json` is the built theme and `t3/frostline.png` is its background. Copy both to `~/.t3/userdata/themes/`.

## KDE
Design source: [frostline-design-language.md](frostline-design-language.md). Shared colors and geometry live in `build/tokens.py`. The generators also contain toolkit-specific adjustments.

## Rebuild
Run from `build/`, in this order (each is idempotent):

    python3 -I build_colors.py     # color scheme, Konsole scheme, wallpaper package (integer-scaled 320x180 pixel art)
    python3 -I build_plasma.py     # Plasma theme: panel, popups, tooltips, widget cards, task buttons
    python3 -I build_kvantum.py    # Qt widget style (Kvantum SVG + kvconfig)
    python3 -I build_gtk.py        # gtk-3.0 / gtk-4.0 gtk.css
    python3 -I build_cursor.py     # requires installed Catppuccin Mocha Sapphire, PyGObject, librsvg and pycairo
    python3 -I build_system.py     # global theme package, splash, Konsole profile, kdeglobals/kwinrc/etc. via kwriteconfig6
    sudo python3 -I install_login.py --apply   # login screen assets + greeter config (root)

`stylegallery/` is a Qt Widgets program that renders every control with a given style (`gallery -style kvantum out.png`), and `preview.py` composites a grab over the blurred wallpaper. Use them to check style work by pixels.

## What is installed where
- `~/.local/share/color-schemes/Frostline.colors`, `~/.local/share/plasma/desktoptheme/Frostline`, `~/.local/share/plasma/look-and-feel/org.frostline.theme`, `~/.local/share/wallpapers/Frostline`
- `~/.config/Kvantum/Frostline` (selected in `~/.config/Kvantum/kvantum.kvconfig`)
- Klassy window decoration settings in `~/.config/klassy/klassyrc`; blur in `~/.config/kwinrc` (`[Effect-better-blur-dx]`)
- Login: `/usr/local/share/{plasma,wallpapers,color-schemes}`, greeter config in `/var/lib/plasmalogin/.config` (originals saved as `*.pre-frostline`)

## Refinement and recovery

The original backup is in `backup-2026-12-18`. The pre-refinement archives in `backup-refinement-20261218` are relative to the home directory. Inspect with `tar tzf` before restoring individual files. The first archive covers the theme sources, Kvantum, GTK CSS, Plasma style, cursor selection and KWin settings. The second covers GTK settings and global theme defaults. After restoring, reselect the previous cursor with `plasma-apply-cursortheme catppuccin-mocha-sapphire-cursors` and reopen apps.

The greeter uses the system copies under `/usr/local/share`. Its wallpaper override is `/etc/plasmalogin.conf.d/80-frostline.conf`. Remove that override to revert to the inherited wallpaper. The greeter's existing config files were backed up with the suffix `.before-refinement`. Leave the older `.pre-frostline` backup intact.

## Verified

- Qt Widgets with Kvantum and IBM Plex Sans 10.5pt produced 28px buttons, inputs, lists and trees. The gallery showed a solid 2px accent focus ring and translucent list backgrounds. The menu measured 60 by 104px for three actions and a separator.
- GTK 3 and 4 test widgets measured 28px for buttons, entries and rows, 30 by 18px for switches, and 52px for a standalone header. Application overrides may differ.
- Better Blur DX 2.6 uses strength 8, saturation 135 and zero noise. Its dual Kawase filter approximates the T3 blur. The radius is not a CSS pixel setting.
- The cursor uses recolored Catppuccin Volantes geometry and hotspots. Copyright and license files ship with the theme.
- The Plasma Login Manager assets match the desktop copies. The live greeter still needs a visual check at the next login.

## Limits

Qt Quick, applications with their own chrome, and sandboxed applications may ignore the widget theme. A native decoration stays compact above an existing toolbar. The floating Plasma panel keeps rounded corners. The compositor blurs whatever is behind a window, which can differ from T3's fixed wallpaper. Reopen existing applications to load updated styles.
