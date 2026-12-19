"""Refresh only Frostline assets and appearance settings for Plasma Login Manager."""
import configparser
from pathlib import Path
import os
import shutil
import subprocess
import sys

SOURCE = Path(os.path.expanduser('~' + os.environ.get('SUDO_USER', ''))) / '.local/share'
DEST = Path('/usr/local/share')
CONF = Path('/var/lib/plasmalogin/.config')
DROP = Path('/etc/plasmalogin.conf.d/80-frostline.conf')
ASSETS = ('plasma/desktoptheme/Frostline', 'plasma/look-and-feel/org.frostline.theme',
          'wallpapers/Frostline', 'color-schemes/Frostline.colors', 'icons/Frostline')
WALL = (DEST / 'wallpapers/Frostline/contents/images/2560x1440.png').as_uri()


def settings():
    colors = configparser.ConfigParser(interpolation=None)
    colors.optionxform = str
    with (SOURCE / 'color-schemes/Frostline.colors').open() as f:
        colors.read_file(f)
    for group in colors.sections():
        if group.startswith(('Colors:', 'ColorEffects:')) or group == 'WM':
            for key, value in colors[group].items():
                yield 'kdeglobals', group, key, value
    for key, value in [('ColorScheme', 'Frostline'), ('AccentColor', '127,180,216'),
                       ('font', 'IBM Plex Sans,10.5,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'),
                       ('fixed', 'Maple Mono NF,10.5,-1,5,400,0,0,0,0,0,0,0,0,0,0,1')]:
        yield 'kdeglobals', 'General', key, value
    yield 'kdeglobals', 'KDE', 'LookAndFeelPackage', 'org.frostline.theme'
    yield 'kdeglobals', 'Icons', 'Theme', 'Papirus-Dark'
    yield 'plasmarc', 'Theme', 'name', 'Frostline'
    yield 'kcminputrc', 'Mouse', 'cursorTheme', 'Frostline'


def main():
    changes = list(settings())
    for asset in ASSETS:
        assert (SOURCE / asset).exists(), asset
    if sys.argv[1:] != ['--apply']:
        print('Dry run:', len(changes), 'appearance keys,', len(ASSETS), 'assets and', DROP)
        return
    if os.geteuid() != 0:
        sys.exit('Use sudo python3 -I install_login.py --apply')
    for asset in ASSETS:
        src, dst = SOURCE / asset, DEST / asset
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.is_dir():
            def existing_aliases(directory, names):
                base = Path(directory)
                target = dst / base.relative_to(src)
                return [name for name in names if (base / name).is_symlink()
                        and (target / name).is_symlink()
                        and (base / name).readlink() == (target / name).readlink()]
            shutil.copytree(src, dst, symlinks=True, dirs_exist_ok=True, ignore=existing_aliases)
        else:
            shutil.copyfile(src, dst)
            dst.chmod(0o644)
    # Let KConfig preserve unrelated greeter preferences and file ownership.
    run = ['/usr/bin/runuser', '-u', 'plasmalogin', '--']
    for name in sorted({change[0] for change in changes}):
        path = CONF / name
        backup = CONF / (name + '.before-refinement')
        if path.exists() and not backup.exists():
            subprocess.run(run + ['/usr/bin/cp', '-p', str(path), str(backup)], check=True)
    for name, group, key, value in changes:
        args = ['--file', str(CONF / name), '--group', group, '--key', key]
        subprocess.run(run + ['/usr/bin/kwriteconfig6', *args, '--', value], check=True)
    DROP.parent.mkdir(parents=True, exist_ok=True)
    DROP.write_text('[Greeter]\nWallpaperPluginId=org.kde.image\n\n'
                    f'[Greeter][Wallpaper][org.kde.image][General]\nImage={WALL}\nPreviewImage={WALL}\n')
    DROP.chmod(0o644)
    for groups, key, expected in [
            (['Greeter'], 'WallpaperPluginId', 'org.kde.image'),
            (['Greeter', 'Wallpaper', 'org.kde.image', 'General'], 'Image', WALL)]:
        args = [arg for group in groups for arg in ('--group', group)]
        value = subprocess.check_output(run + ['/usr/bin/kreadconfig6', '--file', str(DROP),
                                               *args, '--key', key], text=True).strip()
        if value != expected:
            sys.exit(f'Failed wallpaper verification: {key}')
    subprocess.run(run + ['/usr/bin/test', '-r', str(DEST / 'wallpapers/Frostline/contents/images/2560x1440.png')], check=True)
    for name, group, key, value in changes:
        args = ['--file', str(CONF / name), '--group', group, '--key', key]
        result = subprocess.check_output(run + ['/usr/bin/kreadconfig6', *args], text=True)
        if result.rstrip() != value:
            sys.exit(f'Failed verification: {name} {group} {key}')
    print('Verified', len(changes), 'greeter settings')


if __name__ == '__main__':
    main()
