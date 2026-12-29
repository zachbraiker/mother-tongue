#!/usr/bin/env python3
"""Verify that the complete snapshot's deployable files have not changed."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'dist'
expected=json.loads((ROOT/'release-manifest.json').read_text())['dist_sha256']
actual={p.relative_to(D).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in D.rglob('*') if p.is_file()}
if expected!=actual:
    missing=sorted(expected.keys()-actual.keys());extra=sorted(actual.keys()-expected.keys())
    changed=sorted(k for k in expected.keys()&actual.keys() if expected[k]!=actual[k])
    raise SystemExit(f'Snapshot mismatch: missing={missing}, extra={extra}, changed={changed}')
print(f'All {len(actual)} files exactly match the exported release.')
