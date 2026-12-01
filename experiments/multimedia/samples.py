"""Generate and locally validate synthetic Apple TV media test fixtures."""

import argparse
import json
from pathlib import Path
import subprocess


FORMATS = [
    ("480p", 854, 480, "baseline", "3.0", 30, 1000),
    ("720p", 1280, 720, "main", "3.1", 30, 2200),
    ("1080p", 1920, 1080, "high", "4.0", 30, 4200),
]
DEFAULT_OUTPUT = Path(__file__).with_name("output")


def ffmpeg(*arguments, cwd):
    subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", *arguments],
        cwd=cwd, check=True,
    )


def generate(directory):
    directory.mkdir(parents=True)
    for name, width, height, profile, level, fps, bitrate in FORMATS:
        ffmpeg(
            "-f", "lavfi", "-i", f"testsrc2=size={width}x{height}:rate={fps}",
            "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000",
            "-t", "8", "-c:v", "libx264", "-profile:v", profile, "-level:v", level,
            "-pix_fmt", "yuv420p", "-g", str(fps * 2), "-sc_threshold", "0",
            "-b:v", f"{bitrate}k", "-maxrate", f"{bitrate}k",
            "-bufsize", f"{2 * bitrate}k", "-c:a", "aac", "-profile:a", "aac_low",
            "-ac", "2", "-b:a", "128k", "-movflags", "+faststart",
            f"{name}.mp4", cwd=directory,
        )
        ffmpeg(
            "-i", f"{name}.mp4", "-frames:v", "1", "-vf", "scale=320:-2",
            "-update", "1", f"{name}.jpg", cwd=directory,
        )
    ffmpeg(
        "-i", "720p.mp4", "-map", "0", "-c", "copy", "-f", "hls", "-hls_time", "2",
        "-hls_playlist_type", "vod", "-hls_segment_type", "mpegts",
        "-hls_segment_filename", "720p-%02d.ts", "720p.m3u8", cwd=directory,
    )


def probe(file, directory):
    streams = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-of", "json", file,
    ], cwd=directory))["streams"]
    video, audio = (next(item for item in streams if item["codec_type"] == kind)
                    for kind in ("video", "audio"))
    return {
        "file": file,
        "video": video["codec_name"],
        "profile": video["profile"],
        "level": video["level"],
        "size": [video["width"], video["height"]],
        "fps": video["r_frame_rate"],
        "pixel_format": video["pix_fmt"],
        "audio": audio["codec_name"],
        "audio_profile": audio["profile"],
        "sample_rate": audio["sample_rate"],
        "channels": audio["channels"],
    }


def validate(directory):
    cases = [(*entry, f"{entry[0]}.mp4") for entry in FORMATS]
    cases.append((*FORMATS[1], "720p.m3u8"))
    playlist = (directory / "720p.m3u8").read_text(encoding="ascii").splitlines()
    listed = [line for line in playlist if line and not line.startswith("#")]
    if (
        listed != [f"720p-{index:02}.ts" for index in range(4)]
        or "#EXT-X-PLAYLIST-TYPE:VOD" not in playlist
        or "#EXT-X-ENDLIST" not in playlist
    ):
        raise ValueError("Unexpected local HLS playlist")
    reports = []
    for _, width, height, profile, level, fps, _, file in cases:
        result = probe(file, directory)
        expected_profile = "Constrained Baseline" if profile == "baseline" else profile.title()
        expected = {
            "file": file, "video": "h264", "profile": expected_profile,
            "level": int(level.replace(".", "")), "size": [width, height], "fps": f"{fps}/1",
            "pixel_format": "yuv420p", "audio": "aac", "audio_profile": "LC",
            "sample_rate": "48000", "channels": 2,
        }
        if result != expected:
            raise ValueError(f"Unexpected format: {result}")
        ffmpeg("-xerror", "-i", file, "-map", "0:v:0", "-map", "0:a:0",
               "-f", "null", "-", cwd=directory)
        reports.append(result)
    return reports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--verify-only", action="store_true")
    options = parser.parse_args()
    if not options.verify_only:
        generate(options.output)
    print(json.dumps(validate(options.output), indent=2))


if __name__ == "__main__":
    main()
