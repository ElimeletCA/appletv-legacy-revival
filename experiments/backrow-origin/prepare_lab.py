"""Stage the existing XML and media fixtures for a loopback-only origin."""

from pathlib import Path
import runpy
from shutil import copyfile
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / ".local" / "m11" / "site"
ORIGIN = "https://catalogo.legacy-revival.test:8443"


def main():
    catalogue = runpy.run_path(str(ROOT / "experiments" / "backrow-ui" / "catalog.py"))
    samples = catalogue["SAMPLES"]
    media = catalogue["MEDIA"]
    assets = [media / f"{sample}.{extension}" for sample in samples for extension in ("jpg", "mp4")]
    for asset in assets:
        if not asset.is_file():
            raise FileNotFoundError(asset)

    (SITE / "media").mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as staging:
        generated = Path(staging) / "xml"
        catalogue["generate"](generated)
        for xml in generated.glob("*.xml"):
            content = xml.read_text(encoding="utf-8").replace(catalogue["ORIGIN"], ORIGIN)
            (SITE / xml.name).write_text(content, encoding="utf-8")
    for asset in assets:
        copyfile(asset, SITE / "media" / asset.name)


if __name__ == "__main__":
    main()
