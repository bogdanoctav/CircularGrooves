#!/usr/bin/env python3
"""Write samples/kits.json from the kit folders inside samples/.

Every sub-folder of samples/ is one kit; its audio files are the kit's samples.
A static web server cannot list folders, so the app reads this file instead.
Run it again whenever you add, rename or remove a kit or a sample:

    python3 tools/make-kits.py
"""
import json
import pathlib

AUDIO = {".wav", ".mp3", ".ogg", ".oga", ".m4a", ".aac", ".flac", ".aif", ".aiff", ".webm"}
root = pathlib.Path(__file__).resolve().parent.parent / "samples"
kits = []
for folder in sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith(".")):
    files = sorted(f.name for f in folder.iterdir() if f.is_file() and f.suffix.lower() in AUDIO)
    if files:
        kits.append({"name": folder.name, "folder": folder.name, "files": files[:64]})
(root / "kits.json").write_text(json.dumps(kits, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"{len(kits)} kit(s) written to {root / 'kits.json'}")
for k in kits:
    print(f"  {k['name']}: {len(k['files'])} samples")
