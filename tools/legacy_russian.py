"""Prepare local CP1251 packs for community translations that replace en_US."""
import argparse
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path


def convert(source, dest):
    source, dest = source.resolve(), dest.resolve()
    if source == dest or source in dest.parents:
        raise ValueError("Choose a separate output directory")
    for manifest in sorted(source.glob("*/*.mqxml")):
        folder = dest / manifest.parent.name
        shutil.copytree(manifest.parent, folder, dirs_exist_ok=True)
        for filename, tag, attr in [(manifest.name, "Quest", "lang"), ("Text.xml", ".", "id")]:
            path = folder / filename
            tree = ET.parse(path)
            parent = tree.find(tag) if tag != "." else tree.getroot()
            russian = [e for e in parent if e.get(attr) == "ru_RU"]
            if not russian:
                raise ValueError(f"{path.name} has no Russian translation")
            for entry in list(parent):
                if entry.get(attr) == "en_US":
                    parent.remove(entry)
            for entry in russian:
                entry.set(attr, "en_US")
            path.write_bytes(ET.tostring(tree.getroot(), encoding="unicode").encode("cp1251"))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    convert(args.source, args.output)
