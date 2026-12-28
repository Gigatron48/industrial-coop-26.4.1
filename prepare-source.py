"""Reconstruct the exact local beta source from the authorized upstream and patch.
Only creates a new destination directory. Does not install into Minecraft or publish anything.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request

HERE = Path(__file__).resolve().parent
BASE = "6eefe9ba738b2b6d7161f1782d3757d086086c63"
TREE = "5d219fb5e768ebbfab5004651a35229f07809b33"
PATCH_SHA256 = "4eb614dde5329900517bb67c2c479e5595a9beee86061eef61ae6eb0e5416ca5"

def git(*args, cwd=None):
    return subprocess.check_output(["git", *map(str, args)], cwd=cwd, text=True).strip()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="A new, nonexistent work directory")
    args = parser.parse_args()
    patch = HERE / "port-26.4.1.patch"
    if hashlib.sha256(patch.read_bytes()).hexdigest() != PATCH_SHA256:
        raise SystemExit("Patch checksum mismatch")
    root = args.destination.resolve()
    root.mkdir(parents=True, exist_ok=False)
    upstream = root / "upstream"
    git("clone", "--no-checkout", "https://github.com/Warfactory-Official/ntm-next.git", upstream)
    git("checkout", "--detach", BASE, cwd=upstream)
    git("apply", "--index", "--check", patch, cwd=upstream)
    git("apply", "--index", patch, cwd=upstream)
    if git("write-tree", cwd=upstream) != TREE:
        raise SystemExit("Reconstructed source tree mismatch")
    print("Source tree matches the local beta revision.")
    compiledeps = root / "compiledeps"
    compiledeps.mkdir()
    for dep in json.loads((HERE / "compile-dependencies.json").read_text(encoding="utf-8")):
        name = Path(dep["filename"])
        if name.name != dep["filename"]:
            raise SystemExit("Invalid dependency filename")
        request = urllib.request.Request(dep["url"], headers={"User-Agent": "Industrial-Coop-Source-Builder/1.0"})
        with urllib.request.urlopen(request, timeout=60) as response:
            data = response.read()
        if hashlib.sha512(data).hexdigest() != dep["sha512"]:
            raise SystemExit("Dependency checksum mismatch: " + name.name)
        (compiledeps / name).write_bytes(data)
        print("Verified compile dependency:", name.name)
    print("Prepared source.")
    print("With JDK 25, run the Gradle wrapper in", upstream, "with task :neoforge:jar.")

if __name__ == "__main__":
    main()
