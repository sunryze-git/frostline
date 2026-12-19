"""Frostline system settings: one table drives both the live KDE config and the global theme (look-and-feel) defaults."""
import os, sys, json, subprocess, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tokens import *
from build_colors import write

HOME = os.path.expanduser('~')
WALL = os.path.join(HOME, '.local/share/wallpapers/Frostline/contents/images/2560x1440.png')
CURSOR = 'Frostline'

# (file, group, key) -> value. Order is kept.
SETTINGS = [
    # Better Blur DX 2.6 uses three downsample passes and integer offset 4 at step 8.
    ('kwinrc', 'Effect-better-blur-dx', 'BlurStrength', '8'),
    ('kwinrc', 'Effect-better-blur-dx', 'ForceContrastParams', 'true'),
    ('kwinrc', 'Effect-better-blur-dx', 'Saturation', '135'),
    ('kwinrc', 'Effect-better-blur-dx', 'NoiseStrength', '0'),
    ('kdeglobals', 'KDE', 'widgetStyle', 'kvantum'),
    ('kdeglobals', 'General', 'ColorScheme', 'Frostline'),
    ('kdeglobals', 'General', 'AccentColor', kde(ACCENT)),
    ('kdeglobals', 'General', 'fixed', f'{FONT_MONO},{FONT_PT:g},-1,5,400,0,0,0,0,0,0,0,0,0,0,1'),
    ('kdeglobals', 'General', 'font', f'{FONT},{FONT_PT:g},-1,5,400,0,0,0,0,0,0,0,0,0,0,1'),
    ('kdeglobals', 'General', 'menuFont', f'{FONT},{FONT_PT:g},-1,5,400,0,0,0,0,0,0,0,0,0,0,1'),
    ('kdeglobals', 'General', 'toolBarFont', f'{FONT},{FONT_PT:g},-1,5,400,0,0,0,0,0,0,0,0,0,0,1'),
    ('kdeglobals', 'General', 'smallestReadableFont', f'{FONT},{FONT_SM_PT:g},-1,5,400,0,0,0,0,0,0,0,0,0,0,1'),
    ('kdeglobals', 'WM', 'activeFont', f'{FONT},{FONT_PT:g},-1,5,500,0,0,0,0,0,0,0,0,0,0,1'),
    ('kdeglobals', 'WM', 'inactiveFont', f'{FONT},{FONT_PT:g},-1,5,500,0,0,0,0,0,0,0,0,0,0,1'),
    ('kdeglobals', 'Icons', 'Theme', 'Papirus-Dark'),
    ('plasmarc', 'Theme', 'name', 'Frostline'),
    ('kcminputrc', 'Mouse', 'cursorTheme', CURSOR),
    ('kwinrc', 'org.kde.kdecoration2', 'library', 'org.kde.klassy'),
    ('kwinrc', 'org.kde.kdecoration2', 'theme', 'Klassy'),
    # Keep the decoration compact above application toolbars.
    ('klassy/klassyrc', 'TitleBarSpacing', 'TitleAlignment', 'AlignLeft'),
    ('klassy/klassyrc', 'TitleBarSpacing', 'TitleBarTopMargin', '7'),
    ('klassy/klassyrc', 'TitleBarSpacing', 'TitleBarBottomMargin', '7'),
    ('klassy/klassyrc', 'TitleBarSpacing', 'LockTitleBarTopBottomMargins', 'true'),
    ('klassy/klassyrc', 'TitleBarSpacing', 'TitleBarLeftMargin', '12'),
    ('klassy/klassyrc', 'TitleBarSpacing', 'TitleBarRightMargin', '12'),
    ('klassy/klassyrc', 'TitleBarSpacing', 'LockTitleBarLeftRightMargins', 'true'),
    ('klassy/klassyrc', 'TitleBarSpacing', 'TitleSidePadding', '0'),
    ('klassy/klassyrc', 'Windeco', 'IconSize', 'IconSmall'),
    ('klassy/klassyrc', 'ButtonSizing', 'ScaleBackgroundPercent', '130'),
    ('klassy/klassyrc', 'Windeco', 'DrawTitleBarSeparator', 'false'),
    ('klassy/klassyrc', 'Windeco', 'MatchTitleBarToApplicationColor', 'false'),
    ('klassy/klassyrc', 'TitleBarOpacity', 'OverrideTitleBarOpacityActive', 'true'),
    ('klassy/klassyrc', 'TitleBarOpacity', 'OverrideTitleBarOpacityInactive', 'true'),
    ('klassy/klassyrc', 'TitleBarOpacity', 'TitleBarOpacityActive', str(round(ALPHA_FRAME * 100))),
    ('klassy/klassyrc', 'TitleBarOpacity', 'TitleBarOpacityInactive', str(round(ALPHA_FRAME * 100))),
    ('klassy/klassyrc', 'ButtonSizing', 'ButtonSpacingLeft', str(GAP_XS)),
    ('klassy/klassyrc', 'ButtonSizing', 'ButtonSpacingRight', str(GAP_XS)),
    ('klassy/klassyrc', 'ButtonSizing', 'LockButtonSpacingLeftRight', 'true'),
    ('ksplashrc', 'KSplash', 'Engine', 'KSplashQML'),
    ('ksplashrc', 'KSplash', 'Theme', 'org.frostline.theme'),
    ('kscreenlockerrc', 'Greeter][Wallpaper][org.kde.image][General', 'Image', 'file://' + WALL),
    ('kscreenlockerrc', 'Greeter][Wallpaper][org.kde.image][General', 'PreviewImage', 'file://' + WALL),
]

# keys that live in the look-and-feel `defaults` file (the global theme applies these when selected)
LNF_DEFAULTS = [
    ('kdeglobals', 'KDE', 'widgetStyle', 'kvantum'),
    ('kdeglobals', 'General', 'ColorScheme', 'Frostline'),
    ('kdeglobals', 'Icons', 'Theme', 'Papirus-Dark'),
    ('plasmarc', 'Theme', 'name', 'Frostline'),
    ('kcminputrc', 'Mouse', 'cursorTheme', CURSOR),
    ('kwinrc', 'org.kde.kdecoration2', 'library', 'org.kde.klassy'),
    ('kwinrc', 'org.kde.kdecoration2', 'theme', 'Klassy'),
    ('ksplashrc', 'KSplash', 'Engine', 'KSplashQML'),
    ('ksplashrc', 'KSplash', 'Theme', 'org.frostline.theme'),
]


def kw(file, group, key, value):
    cmd = ['kwriteconfig6', '--file', file]
    for g in group.split(']['):
        cmd += ['--group', g]
    cmd += ['--key', key, value]
    subprocess.run(cmd, check=True)


def apply_settings():
    # Spectacle's editor paints translucent content without requesting background blur.
    group = 'Effect-better-blur-dx'
    args = ['kreadconfig6', '--file', 'kwinrc', '--group', group, '--key']
    if subprocess.check_output([*args, 'BlurMatching', '--default', 'true'], text=True).strip() == 'true':
        classes = subprocess.check_output([*args, 'WindowClasses'], text=True).splitlines()
        if 'org.kde.spectacle' not in classes:
            kw('kwinrc', group, 'WindowClasses', '\n'.join(classes + ['org.kde.spectacle']))
    for file, group, key, value in SETTINGS:
        kw(file, group, key, value)
    for d in ('gtk-3.0', 'gtk-4.0'):
        p = f'{d}/settings.ini'
        kw(p, 'Settings', 'gtk-cursor-theme-name', CURSOR)
        kw(p, 'Settings', 'gtk-font-name', f'{FONT} {FONT_PT:g}')
    kw('klassy/klassyrc', 'Global', 'LookAndFeelSet', 'org.frostline.theme')


def lnf():
    base = os.path.join(HOME, '.local/share/plasma/look-and-feel/org.frostline.theme')
    meta = {"KPackageStructure": "Plasma/LookAndFeel",
            "KPlugin": {"Authors": [{"Name": "Frostline"}], "Description": "Frostline glass global theme",
                        "Id": "org.frostline.theme", "License": "GPLv2+", "Name": "Frostline", "Version": "1.0"}}
    write(os.path.join(base, 'metadata.json'), json.dumps(meta, indent=4) + '\n')
    lines = []
    for file, group, key, value in LNF_DEFAULTS:
        lines.append(f'[{file}][{group}]\n{key}={value}\n')
    write(os.path.join(base, 'contents/defaults'), '\n'.join(lines))


SPLASH_QML = f"""import QtQuick

// Frostline splash: the wallpaper, a glass card, and an accent progress line driven by the session stage.
Rectangle {{
    id: root
    color: "{CANVAS}"
    property int stage: 0
    onStageChanged: bar.target = Math.min(stage / 6, 1)

    Image {{
        anchors.fill: parent
        source: "images/wallpaper.png"
        fillMode: Image.PreserveAspectCrop
        smooth: false
    }}
    Rectangle {{
        id: card
        anchors.centerIn: parent
        width: 280; height: 64
        radius: {R_CARD}
        color: Qt.rgba({rgb(TINT_CARD)[0]}/255, {rgb(TINT_CARD)[1]}/255, {rgb(TINT_CARD)[2]}/255, {ALPHA_CARD:.3f})
        border.width: 1
        border.color: Qt.rgba(1, 1, 1, {EDGE})
        Rectangle {{
            id: track
            anchors {{ left: parent.left; right: parent.right; verticalCenter: parent.verticalCenter; margins: 24 }}
            height: 3; radius: 2
            color: Qt.rgba(1, 1, 1, 0.16)
            Rectangle {{
                id: bar
                property real target: 0
                height: parent.height; radius: 2
                color: "{ACCENT}"
                width: parent.width * target
                Behavior on width {{ NumberAnimation {{ duration: 400; easing.type: Easing.OutCubic }} }}
            }}
        }}
    }}
}}
"""


def splash():
    base = os.path.join(HOME, '.local/share/plasma/look-and-feel/org.frostline.theme/contents/splash')
    write(os.path.join(base, 'Splash.qml'), SPLASH_QML)
    os.makedirs(os.path.join(base, 'images'), exist_ok=True)
    shutil.copyfile(WALL, os.path.join(base, 'images/wallpaper.png'))


def konsole_profile():
    prof = f"""[Appearance]
ColorScheme=Frostline
Font=Maple Mono NF,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1

[General]
Name=Default
Parent=FALLBACK/

[Scrolling]
HistoryMode=2
"""
    write(os.path.join(HOME, '.local/share/konsole/Default.profile'), prof)


if __name__ == '__main__':
    lnf()
    splash()
    konsole_profile()
    apply_settings()
