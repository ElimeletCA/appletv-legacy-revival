"""Acquire and inspect the exact public AppleTV3,1 restore archive."""

import argparse
import hashlib
import json
from pathlib import Path
import plistlib
import shutil
import urllib.request
import zipfile


URL = (
    "https://updates.cdn-apple.com/2022/ios/"
    "002-77725-20220309-8070E2E2-28B3-463C-96F0-A6FAC4D86F1D/"
    "AppleTV3,1_8.4.3_12H1006_Restore.ipsw"
)
SIZE = 917781075
SHA256 = "6c8aa9ba2340bd74e79cdefd14d9ce2e06c5e6d2aed611b7802ff5e8f06b76c7"
ROOTFS = "048-37450-138.dmg"
DEFAULT_IPSW = Path("firmware/downloads") / URL.rsplit("/", 1)[1]


def verify(path):
    with path.open("rb") as source:
        digest = hashlib.file_digest(source, "sha256").hexdigest()
    if path.stat().st_size != SIZE or digest != SHA256:
        raise ValueError(f"Unexpected size or SHA-256 for {path}: {digest}")


def acquire(path):
    if path.exists():
        verify(path)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".ipsw.part")
    with urllib.request.urlopen(URL, timeout=60) as response, temporary.open("xb") as output:
        shutil.copyfileobj(response, output, length=1024 * 1024)
    verify(temporary)
    temporary.rename(path)


def inspect(path, extract_directory):
    verify(path)
    with zipfile.ZipFile(path) as archive:
        manifest = plistlib.loads(archive.read("BuildManifest.plist"))
        restore = plistlib.loads(archive.read("Restore.plist"))
        identity, = manifest["BuildIdentities"]
        components = {
            name: entry["Info"]["Path"] for name, entry in identity["Manifest"].items()
        }
        if (
            manifest["SupportedProductTypes"] != ["AppleTV3,1"]
            or restore["ProductType"] != "AppleTV3,1"
            or manifest["ProductBuildVersion"] != "12H1006"
            or restore["ProductBuildVersion"] != "12H1006"
            or identity["Info"]["DeviceClass"] != "j33ap"
            or components["OS"] != ROOTFS
            or restore["SystemRestoreImages"]["User"] != ROOTFS
        ):
            raise ValueError("Manifest and restore identity do not match the target")
        if extract_directory:
            extract_directory.mkdir(parents=True, exist_ok=True)
            output_path = extract_directory / ROOTFS
            temporary = output_path.with_suffix(".dmg.part")
            if output_path.exists():
                raise FileExistsError(output_path)
            with archive.open(ROOTFS) as member, temporary.open("xb") as output:
                shutil.copyfileobj(member, output, length=1024 * 1024)
            temporary.rename(output_path)
        return {
            "url": URL,
            "bytes": SIZE,
            "sha256": SHA256,
            "build": manifest["ProductBuildVersion"],
            "product_version": manifest["ProductVersion"],
            "restore_product_version": restore["ProductVersion"],
            "restore_marketing_version": restore["MarketingVersion"],
            "supported_products": manifest["SupportedProductTypes"],
            "build_train": identity["Info"]["BuildTrain"],
            "device_map": restore["DeviceMap"],
            "restore_behavior": identity["Info"]["RestoreBehavior"],
            "rootfs_zip_bytes": archive.getinfo(ROOTFS).file_size,
            "manifest_components": components,
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ipsw", type=Path, default=DEFAULT_IPSW)
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--extract-rootfs", type=Path)
    parser.add_argument("--report", type=Path)
    options = parser.parse_args()
    if options.download:
        acquire(options.ipsw)
    report = json.dumps(inspect(options.ipsw, options.extract_rootfs), indent=2) + "\n"
    if options.report:
        options.report.parent.mkdir(parents=True, exist_ok=True)
        options.report.write_text(report, encoding="utf-8")
    else:
        print(report, end="")


if __name__ == "__main__":
    main()
