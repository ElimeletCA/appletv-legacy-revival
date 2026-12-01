"""Draw the project's original TV and play mark using the standard library."""

from pathlib import Path
import struct
import sys
import zlib


WIDTH, HEIGHT = 284, 161


def pixel(x, y):
    if not (1 <= x < WIDTH - 1 and 1 <= y < HEIGHT - 1):
        return bytes(4)
    if abs(y - 79) <= 27 and 123 <= x <= 167 - abs(y - 79) * 1.6:
        return bytes((237, 250, 248, 255))
    if 67 <= x <= 216 and 33 <= y <= 125 and (
        x < 73 or x > 210 or y < 39 or y > 119
    ):
        return bytes((89, 236, 206, 255))
    return bytes((15, 29, 45, 255))


def chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))


def main():
    raw = b"".join(b"\0" + b"".join(pixel(x, y) for x in range(WIDTH)) for y in range(HEIGHT))
    image = b"\x89PNG\r\n\x1a\n"
    image += chunk(b"IHDR", struct.pack(">IIBBBBB", WIDTH, HEIGHT, 8, 6, 0, 0, 0))
    image += chunk(b"IDAT", zlib.compress(raw))
    image += chunk(b"IEND", b"")
    Path(sys.argv[1]).write_bytes(image)


if __name__ == "__main__":
    main()
