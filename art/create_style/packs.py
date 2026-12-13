#!/usr/bin/env python3
"""Regenerates all three Create Style packs in order (ae2.py wipes the AE2 textures, so it runs before the importer):
python3 art/create_style/packs.py   (needs Pillow; art/source/ must hold Create Energistics 1.1.2 and the mods in dist/mods)"""
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
for script in ("ae2.py", "ce_import.py", "generate.py"):
    subprocess.run([sys.executable, str(AQUI / script)], check=True)
