#!/usr/bin/env python3
"""exifpeek - Zero-dependency JPEG EXIF/GPS leak checker (<70 lines)."""
from __future__ import annotations
import argparse, sys
from pathlib import Path

def has_exif_or_gps(path: Path) -> dict[str, object]:
    data = path.read_bytes()[:65536]
    is_jpeg = data.startswith(b"\xff\xd8")
    has_exif = b"Exif\x00\x00" in data
    has_gps = b"GPS" in data
    return {"file": path.name, "is_jpeg": is_jpeg, "has_exif": has_exif, "has_gps_hint": has_gps}

def main() -> int:
    p = argparse.ArgumentParser(description="Scan images for hidden EXIF/GPS metadata")
    p.add_argument("files", nargs="+", help="Image file(s)")
    args = p.parse_args()
    for f in args.files:
        path = Path(f)
        if not path.is_file():
            print(f"[SKIP] {f}", file=sys.stderr)
            continue
        r = has_exif_or_gps(path)
        status = "EXIF DETECTED" if r["has_exif"] else "Clean"
        print(f"{r['file']} | {status} | GPS_HINT={r['has_gps_hint']}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
