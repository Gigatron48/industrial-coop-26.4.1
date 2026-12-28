# SPDX-License-Identifier: LGPL-3.0-only
# Modified 2026-12-28: public distribution packaging omits four unverified music recordings.
"""Make an audio-cleared public copy of a locally built Industrial Co-op beta JAR.
Never modifies the input JAR. All other entry bytes are retained.
"""
import argparse
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent
RECORDS = {f"assets/hbm/sounds/music/record_{name}.ogg" for name in ("glass", "lambda_core", "sector_sweep", "vortal_combat")}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    silent = (ROOT / "public-assets/silent-record.ogg").read_bytes()
    with zipfile.ZipFile(args.input) as original:
        names = original.namelist()
        if not RECORDS.issubset(names) or "META-INF/neoforge.mods.toml" not in names:
            raise SystemExit("Not the expected NeoForge beta JAR")
        if "hbm.png" in names or any(n.startswith("net/minecraft/") and n.endswith(".class") for n in names):
            raise SystemExit("Unexpected restricted icon or game classes")
        if any(n.upper().startswith("META-INF/") and n.upper().endswith((".SF", ".RSA", ".DSA", ".EC")) for n in names):
            raise SystemExit("Refusing to alter signed JAR")
        with zipfile.ZipFile(args.output, "x") as packaged:
            for info in original.infolist():
                packaged.writestr(info, silent if info.filename in RECORDS else original.read(info))
    with zipfile.ZipFile(args.input) as original, zipfile.ZipFile(args.output) as packaged:
        if packaged.testzip() is not None or original.namelist() != packaged.namelist():
            raise SystemExit("Archive verification failed")
        for name in original.namelist():
            expected = silent if name in RECORDS else original.read(name)
            if packaged.read(name) != expected:
                raise SystemExit("Unexpected change: " + name)
    print("Public JAR verified; only four music resources replaced by silence.")

if __name__ == "__main__":
    main()
