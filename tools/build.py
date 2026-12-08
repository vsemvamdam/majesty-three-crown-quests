"""Rebuild the three standalone Majesty quests from the original layouts and scripts."""
import argparse
import hashlib
import importlib.util
import json
import random
import re
import shutil
import subprocess
import tempfile
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PIN = "220bae64cb32ba4bbaf2d7b0a2045758b7d9de1a"


def xml(path, tree):
    ET.indent(tree, space="  ")
    ET.ElementTree(tree).write(path, encoding="utf-8", xml_declaration=False)


def build(quest, sdk, maps, out):
    src = ROOT / "quests" / quest
    story = json.loads((src / "story.json").read_text(encoding="utf-8"))
    dest = out / quest
    dest.mkdir(parents=True, exist_ok=True)
    layout = json.loads((src / "map.json").read_text())
    random.seed(layout["seed"])
    world = maps.create_quest(name=quest, **layout)
    maps.write_quest_file(world, dest / "Map.q")
    parsed = maps.read_quest_file(dest / "Map.q")
    assert parsed.quest_name == quest
    assert any(e.object_id == "ABJ1" for p in parsed.unit_patterns_2 for e in p.entries)
    sources = [ROOT / "quests" / "common.gpl", src / "quest.gpl"]
    for source in sources:
        shutil.copyfile(source, dest / source.name)
    with tempfile.TemporaryDirectory() as temp:
        stage = Path(temp)
        for source in sources:
            shutil.copyfile(source, stage / source.name)
        (stage / "compile.gplproj").write_text('source="common.gpl"\nsource="quest.gpl"\n', encoding="ascii")
        command = [str(sdk / "Gplbcc.exe"), "-in", "compile.gplproj", "-out", "Rules.bcd", "-stdout"]
        result = subprocess.run(command, cwd=stage, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        log = result.stdout.decode("ascii", errors="replace")
        if result.returncode or not (stage / "Rules.bcd").is_file() or re.search(r"(?im)^.*(?:error|warning)\s*[:(]", log):
            raise RuntimeError(log)
        shutil.copyfile(stage / "Rules.bcd", dest / "Rules.bcd")
    main = ET.Element("Majesty")
    guid = str(uuid.uuid5(uuid.NAMESPACE_URL, "majesty-three-crown-quests/" + quest)).upper()
    definition = ET.SubElement(main, "Quest", id="{" + guid + "}")
    ET.SubElement(definition, "Name").text = quest
    strings = ET.Element("Majesty")
    for lang in ("en_US", "ru_RU"):
        locale = story[lang]
        ET.SubElement(definition, "DisplayName", lang=lang).text = locale["title"]
        description = ET.SubElement(definition, "Description", lang=lang)
        for key in ("Short", "Long"):
            ET.SubElement(description, key).text = locale[key]
        language = ET.SubElement(strings, "Language", id=lang)
        for key, value in locale["strings"].items():
            ET.SubElement(language, "Text", id=key).text = value
    ET.SubElement(definition, "Difficulty").text = story["difficulty"]
    group = ET.SubElement(ET.SubElement(definition, "DataConfiguration"), "Dataset", base="Majesty")
    load = ET.SubElement(group, "Load")
    ET.SubElement(load, "Template").text = "Map.q"
    ET.SubElement(load, "Strings").text = "Text.xml"
    gpl = ET.SubElement(load, "GPL")
    ET.SubElement(gpl, "Target").text = "Rules.bcd"
    for source in sources:
        ET.SubElement(gpl, "Source").text = source.name
    unload = ET.SubElement(group, "Unload")
    for tag in ("CAM", "GPL", "Constants"):
        ET.SubElement(unload, tag)
    xml(dest / (quest + ".mqxml"), main)
    xml(dest / "Text.xml", strings)
    shutil.copyfile(ROOT / "catalog" / (quest + ".txt"), dest / "README.txt")
    keys = set(story["en_US"]["strings"])
    assert keys == set(story["ru_RU"]["strings"])
    used = set(re.findall(r'"((?:CQ_|IDTXT_)[A-Z_]+)"', sources[1].read_text()))
    assert used <= keys, used - keys
    print(quest, hashlib.sha256((dest / "Rules.bcd").read_bytes()).hexdigest()[:16])


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--sdk", type=Path, required=True)
    cli.add_argument("--map-tool", type=Path, required=True, help=f"BrandonWill/Majesty QuestMapGenerator/rgs_format.py at {PIN}")
    cli.add_argument("--out", type=Path, default=ROOT / "dist")
    cli.add_argument("quests", nargs="*")
    args = cli.parse_args()
    spec = importlib.util.spec_from_file_location("rgs_format", args.map_tool)
    maps = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = maps
    spec.loader.exec_module(maps)
    for name in args.quests or sorted(p.name for p in (ROOT / "quests").iterdir() if p.is_dir()):
        build(name, args.sdk.resolve(), maps, args.out.resolve())
