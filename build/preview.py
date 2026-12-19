"""Composite an RGBA grab over the Frostline wallpaper (blurred like the glass blur) and upscale for review.
usage: python3 -I preview.py IN.png OUT.png [scale]"""
import sys, os
from PIL import Image, ImageFilter

src, dst = sys.argv[1], sys.argv[2]
scale = int(sys.argv[3]) if len(sys.argv) > 3 else 1
im = Image.open(src).convert('RGBA')
wp = Image.open(os.path.expanduser('~/.local/share/wallpapers/Frostline/contents/images/2560x1440.png')).convert('RGBA')
# place the window over the sunset area; blur radius 22px at 1x like the T3 glass
bg = wp.crop((900, 500, 900 + im.width, 500 + im.height)).filter(ImageFilter.GaussianBlur(22))
bg = bg.resize(im.size)
bg.alpha_composite(im)
if scale > 1:
    bg = bg.resize((bg.width * scale, bg.height * scale), Image.NEAREST)
bg.convert('RGB').save(dst)
