"""Check the on-disk contract for the locally built ARMv7 appliance."""

from pathlib import Path
import plistlib
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "firmware"))
from inventory import macho


def main(bundle):
    if bundle.name != "LegacyRevival.frappliance":
        raise ValueError("Unexpected bundle name")
    info = plistlib.loads((bundle / "Info.plist").read_bytes())
    expected = {
        "CFBundleExecutable": "LegacyRevival",
        "CFBundleIdentifier": "org.appletvlegacyrevival.frontrow.appliance",
        "CFBundlePackageType": "BNDL",
        "NSPrincipalClass": "LRAppliance",
        "MinimumOSVersion": "8.0",
        "CFBundleIconFile": "AppIcon.png",
    }
    if any(info.get(key) != value for key, value in expected.items()):
        raise ValueError("Unexpected appliance metadata")
    data = (bundle / info["CFBundleExecutable"]).read_bytes()
    binary = macho(data)
    if not binary or (binary["architecture"], binary["file_type"]) != ("armv7", 8):
        raise ValueError("Expected a thin ARMv7 MH_BUNDLE")
    if binary.get("minimum_ios") != "8.0.0" or binary.get("sdk_ios") != "8.4.0":
        raise ValueError("Expected legacy minimum iOS 8.0 and SDK 8.4 load command")
    count, = struct.unpack_from("<I", data, 16)
    position = 28
    for _ in range(count):
        command, size = struct.unpack_from("<II", data, position)
        if command & 0x7fffffff in {0x32, 0x33, 0x34}:
            raise ValueError(f"Unexpected modern load command {command:#x}")
        position += size
    signature = binary.get("code_signature")
    if not signature or not signature["bytes"] or binary.get("entitlement_keys"):
        raise ValueError("Expected an ad hoc signature without additional entitlements")
    if not any(dep.endswith("/AVFoundation") for dep in binary["dependencies"]):
        raise ValueError("AVFoundation dependency is missing")
    for name in ("AppIcon.png", "MenuIcon.png", "PlexATV3-LICENSE.txt",
                 "Media/480p.mp4", "Media/720p.mp4", "Media/1080p.mp4"):
        if not (bundle / name).stat().st_size:
            raise ValueError(f"Empty bundle resource: {name}")
    print("ARMv7 MH_BUNDLE, iOS 8.0 / SDK 8.4, signature load command and resources verified")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
