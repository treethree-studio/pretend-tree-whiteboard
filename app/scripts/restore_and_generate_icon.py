from pathlib import Path
import base64
from io import BytesIO
from PIL import Image

from generate_app_icon import generate_app_icon

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
SOURCE = ASSETS / 'logo.base64'
LOGO = ASSETS / 'logo.png'

if not SOURCE.exists():
    raise SystemExit('missing deterministic source: assets/logo.base64')

payload = ''.join(SOURCE.read_text(encoding='utf-8').split())
try:
    raw = base64.b64decode(payload, validate=True)
except Exception as exc:
    raise SystemExit(f'invalid base64 logo source: {exc}')

# Validate the restored bytes before replacing the runtime logo.
try:
    with Image.open(BytesIO(raw)) as probe:
        probe.verify()
except Exception as exc:
    raise SystemExit(f'invalid restored PNG: {exc}')

LOGO.write_bytes(raw)
print('restored', LOGO)
generate_app_icon()
