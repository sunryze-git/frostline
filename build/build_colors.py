"""Frostline color scheme (KDE), Konsole scheme, and wallpaper package."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tokens import *
from PIL import Image

HOME = os.path.expanduser('~')
SRC_PNG = os.path.join(HOME, '.t3/userdata/themes/frostline.png')


def block(name, bg, alt, fg, inactive, active, link, visited, neg, neu, pos, focus, hover):
    return f"""[Colors:{name}]
BackgroundAlternate={kde(alt)}
BackgroundNormal={kde(bg)}
DecorationFocus={kde(focus)}
DecorationHover={kde(hover)}
ForegroundActive={kde(active)}
ForegroundInactive={kde(inactive)}
ForegroundLink={kde(link)}
ForegroundNegative={kde(neg)}
ForegroundNeutral={kde(neu)}
ForegroundNormal={kde(fg)}
ForegroundPositive={kde(pos)}
ForegroundVisited={kde(visited)}
"""


def colors():
    common = dict(fg=TEXT, inactive=PLACEHOLDER, active=ACCENT, link=ACCENT, visited=ACCENT_HOVER,
                  neg=ERROR, neu=WARNING, pos=SUCCESS, focus=ACCENT, hover=ACCENT)
    out = []
    out.append(f"""[ColorEffects:Disabled]
Color={kde(CANVAS)}
ColorAmount=0.3
ColorEffect=2
ContrastAmount=0.1
ContrastEffect=0
IntensityAmount=-0.4
IntensityEffect=0

[ColorEffects:Inactive]
ChangeSelectionColor=true
Color={kde(CANVAS)}
ColorAmount=0.2
ColorEffect=3
ContrastAmount=0
ContrastEffect=0
Enable=true
IntensityAmount=0
IntensityEffect=0
""")
    out.append(block('Button', SURFACE_RAISED, '#222a38', **common))
    out.append(block('Complementary', CHROME, CANVAS, **common))
    out.append(block('Header', TINT_FRAME, CHROME, **common))
    sel = dict(common, fg=TEXT, inactive=TEXT_MUTED, active=ACCENT_HOVER, link=ACCENT_HOVER, visited=ACCENT_HOVER)
    out.append(block('Selection', SELECTED_ROW, '#2b3b52', **sel))
    out.append(block('Tooltip', TINT_POPUP, SURFACE_OVERLAY, **common))
    out.append(block('View', SURFACE, SURFACE_RAISED, **common))
    out.append(block('Window', CANVAS, SURFACE, **common))
    out.append(f"""[General]
ColorScheme=Frostline
Name=Frostline
shadeSortColumn=true

[KDE]
contrast=4

[WM]
activeBackground={kde(TINT_FRAME)}
activeBlend={kde(TEXT)}
activeForeground={kde(TEXT)}
inactiveBackground={kde(TINT_FRAME)}
inactiveBlend={kde(PLACEHOLDER)}
inactiveForeground={kde(PLACEHOLDER)}
""")
    return '\n'.join(out)


def konsole():
    # ANSI palette: severity colors from Frostline; magenta/cyan/black/white derived to fit the same chroma and lightness
    pal = [
        ('Color0', '#1c2230'), ('Color1', ERROR), ('Color2', SUCCESS), ('Color3', WARNING),
        ('Color4', ACCENT), ('Color5', '#b9a2e0'), ('Color6', '#8fd0d0'), ('Color7', TEXT_MUTED),
    ]
    bright = [
        ('Color0', '#56627a'), ('Color1', ERROR_FG), ('Color2', SUCCESS_FG), ('Color3', WARNING_FG),
        ('Color4', ACCENT_HOVER), ('Color5', '#cdbbea'), ('Color6', '#a8e0e0'), ('Color7', TEXT),
    ]
    s = ['[Background]\nColor=%s\n' % kde(CODE_BG), '[BackgroundFaint]\nColor=%s\n' % kde(CODE_BG),
         '[BackgroundIntense]\nColor=%s\n' % kde(CODE_BG),
         '[Foreground]\nColor=%s\n' % kde(TERM_FG), '[ForegroundFaint]\nColor=%s\n' % kde(PLACEHOLDER),
         '[ForegroundIntense]\nColor=%s\nBold=false\n' % kde(TEXT)]
    for n, c in pal:
        s.append('[%s]\nColor=%s\n' % (n, kde(c)))
        s.append('[%sFaint]\nColor=%s\n' % (n, kde(mix(c, CODE_BG, .7))))
    for n, c in bright:
        s.append('[%sIntense]\nColor=%s\n' % (n, kde(c)))
    s.append('[General]\nAnchor=0.5,0.5\nBlur=true\nColorRandomization=false\nDescription=Frostline\nOpacity=0.8\nWallpaper=\n')
    return '\n'.join(s)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(text)
    print('wrote', path)


def wallpaper():
    src = Image.open(SRC_PNG).convert('RGB')
    assert src.size == (320, 180), src.size
    base = os.path.join(HOME, '.local/share/wallpapers/Frostline')
    os.makedirs(os.path.join(base, 'contents/images'), exist_ok=True)
    # 320x180 scales by an integer factor to every 16:9 size, so nearest-neighbour keeps pixels exact
    for w, h in [(1280, 720), (1920, 1080), (2560, 1440), (3840, 2160)]:
        k = w // 320
        assert 320 * k == w and 180 * k == h
        src.resize((w, h), Image.NEAREST).save(os.path.join(base, f'contents/images/{w}x{h}.png'), optimize=True)
    src.resize((320, 180), Image.NEAREST).save(os.path.join(base, 'contents/screenshot.png'))
    meta = {"KPackageStructure": "Wallpaper/Images",
            "KPlugin": {"Authors": [{"Name": "Frostline"}], "Id": "Frostline", "License": "CC0-1.0",
                        "Name": "Frostline", "Description": "Pixel-art snowy sunset"}}
    write(os.path.join(base, 'metadata.json'), json.dumps(meta, indent=2) + '\n')


if __name__ == '__main__':
    write(os.path.join(HOME, '.local/share/color-schemes/Frostline.colors'), colors())
    write(os.path.join(HOME, '.local/share/konsole/Frostline.colorscheme'), konsole())
    wallpaper()
