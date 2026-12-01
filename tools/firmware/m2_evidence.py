"""Read narrow compatibility evidence from the already extracted 12H1006 rootfs."""

import argparse
import json
import mmap
from pathlib import Path
import plistlib
import re
import struct

from inventory import c_string, file_hash, macho


LOWTIDE = Path("Applications/AppleTV.app")
CACHE = Path("System/Library/Caches/com.apple.dyld/dyld_shared_cache_armv7")
YOUTUBE = Path("System/Library/PrivateFrameworks/YouTubeATV.framework")
SELECTORS = (
    "BRController", "BRBaseAppliance", "BRAppliance", "BRApplianceCategory",
    "applianceCategories", "controllerForIdentifier:args:", "applianceController",
    "rootController", "brEventAction:", "layoutSubcontrols", "wasPushed", "wasPopped",
    "AddSite", "URLBag", "menuIconURL", "isReadFromLocal", "ATVAppViewController",
    "MCProfileConnection",
)


def image_symbols(data, header, expression):
    header_count, = struct.unpack_from("<I", data, header + 16)
    command_offset = header + 28
    for _ in range(header_count):
        cmd, size = struct.unpack_from("<II", data, command_offset)
        if cmd == 2:
            break
        command_offset += size
    else:
        return []
    symbols, count, strings, length = struct.unpack_from("<4I", data, command_offset + 8)
    if symbols + count * 12 > len(data) or strings + length > len(data):
        raise ValueError("Invalid symbol table offsets")
    names = set()
    for index in range(count):
        name_offset, flags = struct.unpack_from("<IB", data, symbols + index * 12)
        if not 0 < name_offset < length or flags & 0xe0:
            continue
        name = c_string(data, strings + name_offset, strings + length)
        if expression.fullmatch(name):
            names.add((name, "defined" if flags & 0xe else "undefined"))
    return [{"name": name, "kind": kind} for name, kind in sorted(names)]


def collect(root, inventory):
    build = plistlib.loads((root / "System/Library/CoreServices/SystemVersion.plist").read_bytes())
    if build["ProductBuildVersion"] != "12H1006":
        raise ValueError("Expected 12H1006")
    cache_entry, = inventory["caches"]
    image, = (item for item in cache_entry["images"] if item["path"].endswith("/YouTubeATV"))
    lowtide = (root / LOWTIDE / "AppleTV").read_bytes()
    pattern = re.compile(r"_OBJC_CLASS_\$_(?:BRController|BRBaseAppliance|BRAppliance|BRApplianceCategory)")
    with (root / CACHE).open("rb") as stream, mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_READ) as cache:
        yt_symbols = image_symbols(cache, image["cache_offset"], re.compile(
            r"(?:_OBJC_CLASS_\$_(?:YT\w+|RUIYT\w+|UIWebView|WKWebView|AVPlayer\w*)|"
            r"_YouTube\w+|_kRUIYT\w+|_JS(?:EvaluateScript|ObjectCallAsFunction))"
        ))
    resources = []
    for path in sorted((root / YOUTUBE / "English.lproj").glob("*.strings")):
        resources.append({"path": path.relative_to(root).as_posix(), "sha256": file_hash(path),
                          "entries": len(plistlib.loads(path.read_bytes()))})
    partners = plistlib.loads((root / LOWTIDE / "AugmentedPartners.plist").read_bytes())
    dyld = root / "usr/lib/dyld"
    dyld_header = macho(dyld.read_bytes())
    schema = (root / LOWTIDE / "atv.xsd").read_text("utf-8")
    return {
        "build": build["ProductBuildVersion"],
        "sources": {"lowtide_sha256": file_hash(root / LOWTIDE / "AppleTV"),
                    "cache_sha256": cache_entry["sha256"], "dyld_sha256": file_hash(dyld)},
        "lowtide": {
            "null_terminated_strings": {
                name: lowtide.count(name.encode("ascii") + b"\0") for name in SELECTORS
            },
            "class_symbols": image_symbols(lowtide, 0, pattern),
            "local_partners": [{key: partner[key] for key in ("merchant", "isReadFromLocal")}
                               for partner in partners],
            "xml_elements": [name for name in ("search", "searchResults", "videoPlayer",
                                               "httpFileVideoAsset", "httpLiveStreamingVideoAsset")
                             if f'name="{name}"' in schema],
            "profile_service_exists": (
                root / "System/Library/LaunchDaemons/com.apple.managedconfiguration.profiled.plist"
            ).is_file(),
        },
        "dyld": {"architecture": dyld_header["architecture"],
                 "minimum_ios": dyld_header["minimum_ios"]},
        "youtubeatv": {
            "path": image["path"], "cache_offset": image["cache_offset"],
            "direct_dependencies": image["macho"]["dependencies"],
            "selected_nlist_symbols": yt_symbols,
            "english_resources": resources,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rootfs", type=Path)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    result = collect(args.rootfs, json.loads(args.inventory.read_text("utf-8")))
    args.report.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
