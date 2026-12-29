#!/usr/bin/env python3
"""Restore the editable source assets from the bundled exact static release."""
from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
published=ROOT/'dist/media'
source=ROOT/'content/assets'
if not published.is_dir():
    raise SystemExit('The supplied dist/media folder is missing; recover the original package.')
count=0
for path in published.rglob('*'):
    if path.is_file():
        target=source/path.relative_to(published)
        if not target.exists():
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(path,target)
            count+=1
print(f'Restored {count} source assets without replacing existing source files.')
