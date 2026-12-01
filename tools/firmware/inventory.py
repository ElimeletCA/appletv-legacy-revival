"""Read selected Apple TV Mach-O headers and the legacy dyld shared cache."""

import argparse
import hashlib
import json
import mmap
from pathlib import Path
import plistlib
import re
import struct


FOCUS = re.compile(
    r"(^|/)(AppleTV|BackRow|AppleTVKit|AppleTVServices|CoreMedia|MediaToolbox|"
    r"CFNetwork|JavaScriptCore|WebKit|AVFoundation|VideoToolbox|Security|"
    r"CoreFoundation|AirPlay[^/]*|AppleVXD[^/]*|AppleD[^/]*H264[^/]*|"
    r"mDNSResponder|lockdownd|mediaserverd|fairplayd|profiles?|"
    r"ManagedConfiguration|MobileConfiguration|YouTube[^/]*|AppleTV[^/]*|"
    r"IMGSGX543[^/]*|profiled|fairplayd(?:\.T1)?|dyld|libobjc\.A\.dylib)$",
    re.IGNORECASE,
)
DOMAINS = re.compile(rb"https?://([A-Za-z0-9.-]+)")
EVIDENCE_STRINGS = (
    "BRApplication", "BRTopShelf", "ATVAppJavaScript", "ATVAppViewController",
    "isReadFromLocal", "storeBag", "gdata.youtube.com", "youtubei", "ytimg",
    "DACP", "HIDEvent", "AVPlayer", "AddSite", "site.plist",
)
SYMBOL_FOCUS = re.compile(
    r"(BRWindow|BRApplication|BRTopShelf|BRYT|YouTube|ATVApp|AVPlayer|"
    r"SSLSetProtocolVersion|VTDecompressionSession|JSEvaluateScript|"
    r"WebView|AppleTVIR|DMAP|DACP|SGX543)",
    re.IGNORECASE,
)
DYLIB_COMMANDS = {0xC, 0x18, 0x1F, 0x20, 0x23}


def file_hash(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def c_string(data, start, end):
    stop = data.find(b"\0", start, end)
    return data[start:end if stop < 0 else stop].decode("utf-8", "replace")


def version(encoded):
    return ".".join(str(value) for value in
                    (encoded >> 16, (encoded >> 8) & 255, encoded & 255))


def inspect_symbols(data, offset, count, strings, string_bytes, entry_size):
    if offset + count * entry_size > len(data) or strings + string_bytes > len(data):
        return []
    selected = set()
    for index in range(count):
        name_offset, kind = struct.unpack_from("<IB", data, offset + index * entry_size)
        if not name_offset or name_offset >= string_bytes or kind & 0xe0:
            continue
        name = c_string(data, strings + name_offset, strings + string_bytes)
        if SYMBOL_FOCUS.search(name):
            selected.add((name, "undefined" if kind & 0xe == 0 else "defined"))
    return [{"name": name, "kind": kind} for name, kind in sorted(selected)[:16]]


def entitlements(data, offset, size):
    if offset + size > len(data) or size < 12:
        return []
    magic, length, count = struct.unpack_from(">III", data, offset)
    if magic != 0xfade0cc0 or length > size or count > (length - 12) // 8:
        return []
    for index in range(count):
        kind, slot = struct.unpack_from(">II", data, offset + 12 + index * 8)
        if kind != 5 or slot + 8 > length:
            continue
        magic, blob_size = struct.unpack_from(">II", data, offset + slot)
        if magic != 0xfade7171 or blob_size < 8 or slot + blob_size > length:
            continue
        return sorted(plistlib.loads(data[offset + slot + 8:offset + slot + blob_size]
                                     .rstrip(b"\0")))
    return []


def macho(data, offset=0, cached=False):
    magic = data[offset:offset + 4]
    if magic not in (b"\xce\xfa\xed\xfe", b"\xcf\xfa\xed\xfe"):
        return None
    cpu, subtype, file_type, count, commands_size, flags = struct.unpack_from(
        "<6I", data, offset + 4
    )
    result = {
        "cpu_type": cpu,
        "cpu_subtype": subtype,
        "architecture": {6: "armv6", 9: "armv7", 11: "armv7s"}.get(subtype & 255, "other")
        if cpu == 12 else "other",
        "file_type": file_type,
        "flags": flags,
        "dependencies": [],
    }
    is_64_bit = magic == b"\xcf\xfa\xed\xfe"
    position = offset + (32 if is_64_bit else 28)
    end = position + commands_size
    if end > len(data) or count > commands_size // 8:
        raise ValueError(f"Invalid command table at offset {offset}")
    for _ in range(count):
        command, size = struct.unpack_from("<II", data, position)
        if size < 8 or position + size > end:
            raise ValueError(f"Invalid command at offset {position}")
        kind = command & 0x7fffffff
        if kind in DYLIB_COMMANDS or kind == 0xD:
            start, = struct.unpack_from("<I", data, position + 8)
            name = c_string(data, position + start, position + size)
            if kind == 0xD:
                result["install_name"] = name
            else:
                result["dependencies"].append(name)
        elif kind == 0x1 and cached and data[position + 8:position + 24].rstrip(b"\0") == b"__TEXT":
            _, _, _, file_size = struct.unpack_from("<4I", data, position + 24)
            if file_size and offset + file_size <= len(data):
                result["cache_text"] = {
                    "bytes": file_size,
                    "sha256": hashlib.sha256(data[offset:offset + file_size]).hexdigest(),
                }
        elif kind == 0x2:
            sym_offset, symbols, string_offset, string_bytes = struct.unpack_from(
                "<4I", data, position + 8
            )
            result["symbol_table_entries"] = symbols
            result["symbol_string_bytes"] = string_bytes
            result["selected_symbols"] = inspect_symbols(
                data, sym_offset, symbols, string_offset, string_bytes, 16 if is_64_bit else 12
            )
        elif kind == 0x1B:
            result["uuid"] = data[position + 8:position + 24].hex()
        elif kind == 0x25:
            target, sdk = struct.unpack_from("<2I", data, position + 8)
            result["minimum_ios"] = version(target)
            result["sdk_ios"] = version(sdk)
        elif kind == 0x1D:
            signature_offset, signature_size = struct.unpack_from("<2I", data, position + 8)
            result["code_signature"] = {"offset": signature_offset, "bytes": signature_size}
            if not cached:
                result["entitlement_keys"] = entitlements(data, signature_offset, signature_size)
        position += size
    return result


def cache_inventory(path):
    result = {"sha256": file_hash(path), "bytes": path.stat().st_size, "images": []}
    with path.open("rb") as source, mmap.mmap(source.fileno(), 0, access=mmap.ACCESS_READ) as data:
        result["magic"] = data[:16].decode("ascii").strip("\0 ")
        if not result["magic"].startswith("dyld_v1"):
            raise ValueError("Expected legacy dyld cache")
        mappings, mapping_count, images, image_count = struct.unpack_from("<4I", data, 16)
        if mappings + mapping_count * 32 > len(data) or images + image_count * 32 > len(data):
            raise ValueError("Invalid cache table bounds")
        ranges = [struct.unpack_from("<QQQII", data, mappings + index * 32)
                  for index in range(mapping_count)]
        result["image_count"] = image_count
        result["backrow_standalone_images"] = []
        for index in range(image_count):
            address, _, _, string_offset, _ = struct.unpack_from("<QQQII", data, images + index * 32)
            name = c_string(data, string_offset, len(data))
            if "backrow" in name.lower():
                result["backrow_standalone_images"].append(name)
            if not FOCUS.search(name):
                continue
            file_offset = next(offset + address - base for base, size, offset, _, _ in ranges
                               if base <= address < base + size)
            result["images"].append({"path": name, "cache_offset": file_offset,
                                     "macho": macho(data, file_offset, cached=True)})
    return result


def inventory(root):
    output = {"binaries": [], "caches": [], "bundles": [], "appliances": [],
              "services": [], "resources": []}
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not path.is_file():
            continue
        name = "/" + path.relative_to(root).as_posix()
        if "/dyld_shared_cache_" in name and path.suffix == "":
            output["caches"].append({"path": name, **cache_inventory(path)})
        elif path.name == "Info.plist" and ("/Applications/" in name or
                any(FOCUS.search("/" + part.split(".")[0]) for part in path.parts
                    if part.endswith((".bundle", ".framework", ".kext", ".plugin")))):
            with path.open("rb") as source:
                data = plistlib.load(source)
            selected = ("CFBundleIdentifier", "CFBundleExecutable", "CFBundleVersion",
                        "CFBundlePackageType", "CFBundleSupportedPlatforms", "DTSDKName",
                        "DTSDKBuild", "DTXcode", "DTXcodeBuild", "MinimumOSVersion")
            output["bundles"].append({"path": name, "sha256": file_hash(path),
                                      **{key: data[key] for key in selected if key in data}})
        elif path.suffix == ".appliance" and "/AppleTV.app/" in name:
            data = plistlib.loads(path.read_bytes())
            selected = ("FRApplianceIdentifier", "FRPrincipalClass", "FRPrimaryAppliance",
                        "FRRemoteAppliance", "FRAppliancePreferedOrderValue")
            output["appliances"].append({"path": name, "sha256": file_hash(path),
                                         **{key: data[key] for key in selected if key in data}})
        elif "/LaunchDaemons/" in name and re.search(
                r"media|mdns|appletv|airplay|profile|lockdown|fairplay|backboard", name, re.I):
            with path.open("rb") as source:
                data = plistlib.load(source)
            output["services"].append({"path": name, "label": data.get("Label"),
                                       "program": data.get("Program") or
                                       next(iter(data.get("ProgramArguments", [])), None)})
        elif (path.name in {"SystemVersion.plist", "ATVAppJavaScript.js", "atv.xsd",
                            "CPSDKBase.xsd", "AugmentedPartners.plist", "Trailers.plist",
                            "StoreFront.plist", "Templates.plist", "Actions.plist"}
              or "YouTubeATV.framework/English.lproj/" in name):
            output["resources"].append({"path": name, "bytes": path.stat().st_size,
                                        "sha256": file_hash(path)})
        elif (FOCUS.search(name) or ("/Applications/" in name and not path.suffix)):
            with path.open("rb") as source:
                if source.read(4) not in (b"\xce\xfa\xed\xfe", b"\xcf\xfa\xed\xfe"):
                    continue
                with mmap.mmap(source.fileno(), 0, access=mmap.ACCESS_READ) as data:
                    binary = macho(data)
                    hosts = sorted({value.decode("ascii") for value in DOMAINS.findall(data)})
                    evidence = {value: bool(data.find(value.encode("ascii")) >= 0)
                                for value in EVIDENCE_STRINGS}
            output["binaries"].append({"path": name, "bytes": path.stat().st_size,
                                       "sha256": file_hash(path), "macho": binary,
                                       "url_hosts": hosts, "evidence_strings_case_sensitive": evidence})
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rootfs", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    if not args.rootfs.is_dir():
        parser.error("rootfs directory not found")
    result = inventory(args.rootfs)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(", ".join(f"{len(values)} {key}" for key, values in result.items()))


if __name__ == "__main__":
    main()
