from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
SOURCE = ASSETS / 'app-icon.png'
ICON = ASSETS / 'app.ico'


def generate_app_icon():
    if not SOURCE.is_file():
        raise SystemExit('missing app icon source: assets/app-icon.png')

    with Image.open(SOURCE) as source:
        icon = source.convert('RGBA')

    # electron-builder requires a 256x256 frame.
    if icon.width < 256 or icon.height < 256:
        scale = max(256 / icon.width, 256 / icon.height)
        size = (round(icon.width * scale), round(icon.height * scale))
        icon = icon.resize(size, Image.Resampling.LANCZOS)

    icon.save(
        ICON,
        format='ICO',
        sizes=[(size, size) for size in (16, 24, 32, 48, 64, 128, 256)],
    )
    print('generated', ICON)


if __name__ == '__main__':
    generate_app_icon()
