#!/usr/bin/env python3
"""Check that the English/Spanish catalog matches the strings used by the frontend."""
import re, sys
from pathlib import Path

FRONT = Path(__file__).resolve().parents[1] / "src" / "frontend"
sys.path.insert(0, str(FRONT))
import aspro_i18n

used = set()
for name in ("aspro_ui.py", "aspro_session.py"):
    text = (FRONT / name).read_text(encoding="utf8")
    used.update(re.findall(r'\b_\("((?:[^"\\]|\\.)*)"\)', text))
catalog = set(aspro_i18n.ES)
missing = sorted(used - catalog)
unused = sorted(catalog - used)
if missing or unused:
    print("missing in catalog:", missing)
    print("unused in catalog:", unused)
    raise SystemExit(1)
for key, value in aspro_i18n.ES.items():
    if sorted(re.findall(r"{\w+}", key)) != sorted(re.findall(r"{\w+}", value)):
        raise SystemExit("placeholder mismatch: " + key)
aspro_i18n.LANG = "es"
assert aspro_i18n._("File") == "Archivo"
aspro_i18n.LANG = "en"
assert aspro_i18n._("File") == "File"
print("ASPRO_I18N_CATALOG_PASS")
