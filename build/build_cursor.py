"""Recolor the installed Catppuccin Volantes shapes for Plasma and Xcursor."""
import json
from pathlib import Path
import shutil
import struct
import sys
import cairo
import gi
gi.require_version('Rsvg', '2.0')
from gi.repository import Rsvg
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tokens import ACCENT, TINT_FRAME

SOURCE = Path('/usr/share/icons/catppuccin-mocha-sapphire-cursors')
OUT = Path.home() / '.local/share/icons/Frostline'
IMAGE = 0xfffd0002


def render(source, frames):
    # Preserve the source theme's sizes, hotspots, frame delays and aliases.
    data = bytearray(source.read_bytes())
    magic, header, _, count = struct.unpack_from('<4sIII', data)
    assert magic == b'Xcur'
    indices = {}
    for i in range(count):
        kind, size, start = struct.unpack_from('<3I', data, header + i * 12)
        if kind != IMAGE:
            continue
        length, _, _, _, width, height = struct.unpack_from('<6I', data, start)
        frame = indices.get(size, 0)
        indices[size] = frame + 1
        surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, width, height)
        viewport = Rsvg.Rectangle()
        viewport.width, viewport.height = width, height
        frames[frame].render_document(cairo.Context(surface), viewport)
        surface.flush()
        offset = start + length
        data[offset:offset + width * height * 4] = surface.get_data()
    assert all(n == len(frames) for n in indices.values())
    return data


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    # Plasma's Xcursor search path includes ~/.icons.
    alias = Path.home() / '.icons/Frostline'
    alias.parent.mkdir(exist_ok=True)
    if not alias.exists():
        alias.symlink_to(OUT, target_is_directory=True)
    for name in ['LICENSE', 'AUTHORS']:
        shutil.copyfile(SOURCE / name, OUT / name)
    (OUT / 'index.theme').write_text('[Icon Theme]\nName=Frostline\nComment=Frostline palette on Catppuccin Volantes cursors\nInherits=breeze_cursors\n')
    for folder in ['cursors_scalable', 'cursors']:
        (OUT / folder).mkdir(exist_ok=True)
        for path in (SOURCE / folder).iterdir():
            if path.is_symlink():
                alias = OUT / folder / path.name
                if not alias.is_symlink():
                    alias.symlink_to(path.readlink())
    for src in (SOURCE / 'cursors_scalable').iterdir():
        if src.is_symlink():
            continue
        dst = OUT / 'cursors_scalable' / src.name
        dst.mkdir(exist_ok=True)
        shutil.copyfile(src / 'metadata.json', dst / 'metadata.json')
        frames = []
        for frame in json.loads((src / 'metadata.json').read_text()):
            name = frame['filename']
            svg = (src / name).read_text().replace('#74c7ec', ACCENT).replace('#1e1e2e', TINT_FRAME)
            (dst / name).write_text(svg)
            frames.append(Rsvg.Handle.new_from_data(svg.encode()))
        (OUT / 'cursors' / src.name).write_bytes(render(SOURCE / 'cursors' / src.name, frames))


if __name__ == '__main__':
    build()
