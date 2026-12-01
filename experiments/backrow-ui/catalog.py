"""Build a static XML catalogue for the legacy Apple TV runtime."""

import argparse
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET


ORIGIN = "https://legacy-revival.invalid"
SAMPLES = ("480p", "720p", "1080p")
DEFAULT_OUTPUT = Path(__file__).with_name("output")
MEDIA = Path(__file__).parent.parent / "multimedia" / "output"


def add(parent, tag, text=None, **attributes):
    element = ET.SubElement(parent, tag, attributes)
    element.text = text
    return element


def document():
    xml = ET.Element("atv")
    return xml, add(xml, "body")


def link(page):
    return f"atv.loadURL('{ORIGIN}/{page}.xml')"


def catalogue():
    xml, body = document()
    listing = add(body, "listWithPreview", id="catalogue")
    header = add(add(listing, "header"), "simpleHeader")
    add(header, "title", "Biblioteca de prueba")
    items = add(add(add(add(listing, "menu"), "sections"), "menuSection"), "items")
    for sample in SAMPLES:
        item = add(items, "twoLineMenuItem", id=f"sample-{sample}", onSelect=link(sample))
        add(item, "label", f"Patrón de vídeo {sample}")
        add(item, "label2", "H.264 · AAC-LC")
        preview = add(add(item, "preview"), "crossFadePreview")
        add(preview, "image", f"{ORIGIN}/media/{sample}.jpg")
    return xml


def detail(sample):
    xml, body = document()
    item = add(body, "itemDetail", id=f"detail-{sample}")
    add(item, "title", f"Patrón de vídeo {sample}")
    add(item, "summary", "Ocho segundos de vídeo y tono de prueba.")
    add(item, "image", f"{ORIGIN}/media/{sample}.jpg", style="squarePoster")
    shelf = add(add(item, "centerShelf"), "shelf", id="actions", columnCount="4", center="true")
    items = add(add(add(shelf, "sections"), "shelfSection"), "items")
    button = add(items, "actionButton", id="play", onSelect=link(f"play-{sample}"))
    add(button, "title", "Reproducir")
    add(button, "image", "resource://Play.png")
    return xml


def playback(sample):
    xml, body = document()
    player = add(body, "videoPlayer", id=f"player-{sample}")
    asset = add(player, "httpFileVideoAsset", id=f"asset-{sample}")
    add(asset, "mediaURL", f"{ORIGIN}/media/{sample}.mp4")
    add(asset, "title", f"Patrón de vídeo {sample}")
    return xml


def generate(directory):
    pages = {"index": catalogue()}
    for sample in SAMPLES:
        pages[sample] = detail(sample)
        pages[f"play-{sample}"] = playback(sample)
    directory.mkdir(parents=True)
    for name, xml in pages.items():
        ET.indent(xml)
        ET.ElementTree(xml).write(directory / f"{name}.xml", encoding="utf-8", xml_declaration=True)


def verify(directory, schema_path, media):
    from lxml import etree

    xml_parser = etree.XMLParser(resolve_entities=False, no_network=True)
    schema = etree.XMLSchema(etree.parse(str(schema_path), parser=xml_parser))
    expected_pages = {"index.xml", *(f"{s}.xml" for s in SAMPLES),
                      *(f"play-{s}.xml" for s in SAMPLES)}
    files = {path.name: path for path in directory.glob("*.xml")}
    if set(files) != expected_pages:
        raise ValueError(f"Unexpected pages: {sorted(files)}")
    actions = {}
    for name, path in files.items():
        document = etree.parse(str(path), parser=xml_parser)
        schema.assertValid(document)
        actions[name] = [element.get("onSelect") for element in document.xpath("//*[@onSelect]")]
        for element in document.xpath("//image | //mediaURL"):
            if element.text == "resource://Play.png":
                continue
            url = urlsplit(element.text)
            if not url.path.startswith("/media/") or url.netloc != urlsplit(ORIGIN).netloc:
                raise ValueError(f"Unexpected media URI: {element.text}")
            if not (media / Path(url.path).name).is_file():
                raise FileNotFoundError(element.text)
        if name.startswith("play-"):
            expected = f"{ORIGIN}/media/{name.removeprefix('play-').removesuffix('.xml')}.mp4"
            if document.findtext(".//mediaURL") != expected:
                raise ValueError(f"{name} points at the wrong sample")
    # Accept the one documented call shape before executing handlers with the mock host.
    if any(not re.fullmatch(r"atv\.loadURL\('https://legacy-revival\.invalid/[a-z0-9-]+\.xml'\)",
                            action) for handlers in actions.values() for action in handlers):
        raise ValueError("Unexpected JavaScript handler")
    check_javascript(actions)
    print(f"{len(files)} XML pages validated against firmware XSD; {len(SAMPLES)} navigation flows passed")


def check_javascript(actions):
    check = """
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const {actions, samples, origin} = JSON.parse(fs.readFileSync(0, 'utf8'));
for (const [index, sample] of samples.entries()) {
  const stack = ['index.xml'];
  const atv = { loadURL(url) {
    assert.ok(url.startsWith(origin + '/'));
    const page = url.slice(origin.length + 1);
    assert.ok(Object.hasOwn(actions, page));
    stack.push(page);
  }};
  const select = (index) => vm.runInNewContext(actions[stack.at(-1)][index], {atv}, {timeout: 500});
  assert.equal(actions[stack.at(-1)].length, samples.length);
  select(index);
  assert.equal(stack.at(-1), sample + '.xml');
  assert.equal(actions[stack.at(-1)].length, 1);
  select(0);
  assert.equal(stack.at(-1), 'play-' + sample + '.xml');
  assert.deepEqual(actions[stack.at(-1)], []);
  stack.pop();
  stack.pop();
  assert.deepEqual(stack, ['index.xml']);
}
"""
    subprocess.run(["node", "-e", check], text=True, check=True,
                   input=json.dumps({"actions": actions, "samples": SAMPLES, "origin": ORIGIN}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schema", type=Path)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--media", type=Path, default=MEDIA)
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    if not args.verify_only:
        generate(args.output)
    verify(args.output, args.schema, args.media)


if __name__ == "__main__":
    main()
