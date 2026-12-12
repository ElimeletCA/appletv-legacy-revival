"""Assemble deployable files using only tracked source and synthetic media."""
import runpy
import shutil
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
site = Path(sys.argv[1]).resolve()
catalog = runpy.run_path(str(root / "experiments/backrow-ui/catalog.py"))
samples = runpy.run_path(str(root / "experiments/multimedia/samples.py"))
catalog["generate"](site)
media = site / "media"
samples["generate"](media)
samples["validate"](media)
for artifact in media.iterdir():
    if artifact.suffix not in {".mp4", ".jpg"}:
        artifact.unlink()

# An eight-second clip cannot distinguish continued fetching from buffering.
source = media / "480p.mp4"
subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error",
                "-stream_loop", "14", "-i", str(source), "-c", "copy",
                "-movflags", "+faststart", str(media / "continuidad-480p.mp4")], check=True)
shutil.copyfile(root / "deploy/dokploy/index.html", site / "index.html")
shutil.copyfile(root / "experiments/youtube-probe/index.html", site / "youtube.html")
(site / "sample.mp4").symlink_to("media/480p.mp4")
