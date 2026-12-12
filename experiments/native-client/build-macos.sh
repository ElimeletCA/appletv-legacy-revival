#!/bin/bash
set -euo pipefail

here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
pin=cc928765034edac85797d74e46c012eaad196039

if [[ $(uname -s) != Darwin ]]; then
    echo "This build requires macOS and a local Apple toolchain." >&2
    exit 1
fi
: "${SDK_84:?Absolute path to iPhoneOS8.4.sdk from Apple Xcode 6.4}"
: "${LD64_242:?Absolute path to ld64-242 from Apple Xcode 6.4}"
: "${PLEXATV3_SOURCE:?Absolute path to a checkout of PlexATV3}"

kit="$PLEXATV3_SOURCE/Kit"
if [[ "$SDK_84" != /* || "$LD64_242" != /* || "$PLEXATV3_SOURCE" != /* ]]; then
    echo "SDK_84, LD64_242 and PLEXATV3_SOURCE must be absolute paths." >&2
    exit 1
fi
if [[ ! -d "$SDK_84" || ! -x "$LD64_242" ]]; then
    echo "The Apple SDK or linker path is unavailable." >&2
    exit 1
fi
test "$(git -C "$PLEXATV3_SOURCE" rev-parse HEAD)" = "$pin"
git -C "$PLEXATV3_SOURCE" diff --quiet "$pin" -- Kit LICENSE
command -v ldid >/dev/null
xcrun --find clang >/dev/null

media="$here/../multimedia/output"
for name in 480p 720p 1080p; do
    test -s "$media/$name.mp4" || { echo "Missing fixture $name.mp4" >&2; exit 1; }
done
build="${LR_BUILD_DIR:-$here/build}"
bundle="$build/LegacyRevival.frappliance"
if [[ -e "$bundle" ]]; then
    echo "The output bundle already exists. Preserve it under a new name before rebuilding." >&2
    exit 1
fi
mkdir -p "$build"
stage=$(mktemp -d "$build/stage.XXXXXX")
product="$stage/LegacyRevival.frappliance"
mkdir -p "$product/Media"

target=(-target armv7-apple-ios8.0 -isysroot "$SDK_84")
objc=(-fobjc-arc -fvisibility=hidden -DKIT_PREFIX_LK -include "$kit/Core/PXKit.h"
      -I"$kit/Core" -I"$kit/UI")
objects=()
for file in "$here/LegacyRevival.m" "$here/remote_catalogue.m" "$kit/Core/PXRuntime.m" "$kit/Core/PXLog.m" "$kit/UI/PXScreen.m"; do
    object="$stage/$(basename "$file" .m).o"
    xcrun clang "${target[@]}" "${objc[@]}" -Os -Wall -c "$file" -o "$object"
    objects+=("$object")
done
xcrun clang "${target[@]}" -Os -Wall -Wextra -c "$here/catalogue.c" -o "$stage/catalogue.o"
xcrun clang "${target[@]}" -mlinker-version=242 -fuse-ld="$LD64_242" -bundle \
    -Wl,-sdk_version,8.4 "${objects[@]}" "$stage/catalogue.o" -framework Foundation -framework UIKit \
    -framework QuartzCore -framework CoreGraphics -framework AVFoundation -framework CoreMedia \
    -o "$product/LegacyRevival"
ldid -S "$product/LegacyRevival"
python3 - "$here/Info.plist" "$product/Info.plist" "${LR_CATALOGUE_URL:-}" <<'PYCONFIG'
from pathlib import Path
import plistlib
import sys
from urllib.parse import urlsplit

source, destination, url = sys.argv[1:]
info = plistlib.loads(Path(source).read_bytes())
if url:
    parts = urlsplit(url)
    if (parts.scheme != "https" or not parts.hostname or parts.username or parts.password
            or parts.query or parts.fragment or parts.path != "/catalogue.json"):
        raise SystemExit("LR_CATALOGUE_URL must be an HTTPS URL ending in /catalogue.json")
    info["LRCatalogueURL"] = url
Path(destination).write_bytes(plistlib.dumps(info))
PYCONFIG
python3 "$here/make_icon.py" "$product/AppIcon.png"
cp "$product/AppIcon.png" "$product/MenuIcon.png"
cp "$media/480p.mp4" "$media/720p.mp4" "$media/1080p.mp4" "$product/Media/"
cp "$PLEXATV3_SOURCE/LICENSE" "$product/PlexATV3-LICENSE.txt"
python3 "$here/verify_bundle.py" "$product"
mv "$product" "$bundle"
printf '%s\n' "$bundle"
