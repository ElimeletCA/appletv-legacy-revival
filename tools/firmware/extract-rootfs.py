"""Extract verified DMG regular files through 7-Zip without mounting the image."""

import argparse
import hashlib
from pathlib import Path, PureWindowsPath
import subprocess
import tempfile


ROOT = "DonnerTideUpdate12H1006.J33OS"
SHA256 = "9dc671ecc495b8af04954c4e595513b091cb5204c012c03e4b9f87bc116494f2"


def listing(seven_zip, image):
    raw = subprocess.check_output(
        [seven_zip, "l", "-ba", "-slt", "-sccUTF-8", image], encoding="utf-8"
    )
    for entry in raw.split("\n\n"):
        fields = dict(line.split(" = ", 1) for line in entry.splitlines() if " = " in line)
        if fields.get("Folder") != "-" or fields.get("Alternate Stream") == "+":
            continue
        if not fields.get("Mode", "").startswith("-") or "Symbolic Link" in fields:
            continue
        name = fields["Path"]
        path = PureWindowsPath(name)
        if (path.parts[0] != ROOT or path.drive or
                any(part in (".", "..") or ":" in part or "*" in part or "?" in part
                    for part in path.parts)):
            continue
        yield name


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seven_zip", type=Path)
    parser.add_argument("image", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    with args.image.open("rb") as source:
        if hashlib.file_digest(source, "sha256").hexdigest() != SHA256:
            raise ValueError("Not the verified 12H1006 decrypted DMG")
    paths = list(listing(args.seven_zip.resolve(), args.image))
    if not paths:
        raise ValueError("No regular HFSX files found")
    args.destination.mkdir(parents=True)
    with tempfile.TemporaryDirectory(dir=args.destination.parent) as temporary:
        selection = Path(temporary) / "regular.txt"
        selection.write_text("\n".join(paths) + "\n", encoding="utf-8")
        subprocess.run([
            args.seven_zip.resolve(), "x", "-spd", "-sns-", "-scsUTF-8", "-bsp0",
            f"-o{args.destination}", args.image, f"-i@{selection}",
        ], check=True)
    actual = sum(path.is_file() for path in args.destination.rglob("*"))
    if actual != len(paths):
        raise ValueError(f"Selected {len(paths)} regular files, found {actual}")
    print(f"Extracted {actual} regular files")


if __name__ == "__main__":
    main()
