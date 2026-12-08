"""Verify pack contents, two languages, quest IDs, references and SDK map object IDs."""
import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

root = Path(__file__).resolve().parents[1]
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument("--sdk", type=Path, required=True)
cli.add_argument("--dist", type=Path, default=root / "dist")
args = cli.parse_args()
game_units = set()
for definition in (args.sdk / "OriginalQuests" / "Data").glob("*.xml"):
    game_units.update(re.findall(rb'<Description\s+type="Unit"[^>]+\bID="([^"]+)"', definition.read_bytes()))
ids = set()
quests = {p.parent.name for p in (root / "quests").glob("*/story.json")}
assert len(quests) == 3
for quest in sorted(quests):
    source = root / "quests" / quest
    package = args.dist / quest
    cfg = ET.parse(package / (quest + ".mqxml")).find("Quest")
    assert cfg is not None and cfg.findtext("Name") == quest
    assert cfg.get("id") not in ids
    ids.add(cfg.get("id"))
    assert cfg.findtext("Difficulty") in ("Easy", "Medium", "Hard", "Master")
    for tag in ("Template", "Target", "Source", "Strings"):
        for node in cfg.iter(tag):
            assert (package / node.text).is_file()
    dictionary = ET.parse(package / "Text.xml").getroot()
    catalog = json.loads((source / "story.json").read_text(encoding="utf-8"))
    for lang in ("en_US", "ru_RU"):
        texts = {node.get("id"): node.text for node in dictionary.findall(f"Language[@id='{lang}']/Text")}
        assert texts == catalog[lang]["strings"]
        assert cfg.findtext(f"DisplayName[@lang='{lang}']") == catalog[lang]["title"]
        assert all(cfg.findtext(f"Description[@lang='{lang}']/{key}") == catalog[lang][key] for key in ("Short", "Long"))
    layout = json.loads((source / "map.json").read_text())
    for pattern in layout["unit_patterns"]:
        for unit in pattern["entries"]:
            assert unit["id"].encode() in game_units, unit
    assert (package / "Map.q").read_bytes()[:4] == b"RGMa"
    assert (package / "quest.gpl").read_bytes() == (source / "quest.gpl").read_bytes()
    assert (package / "common.gpl").read_bytes() == (source.parent / "common.gpl").read_bytes()
    assert "QA_" not in (package / "quest.gpl").read_text()
    assert set(p.name for p in package.iterdir()) == {quest + ".mqxml", "Map.q", "quest.gpl", "common.gpl", "Rules.bcd", "Text.xml", "README.txt"}
    print(quest, "OK", hashlib.sha256((package / "Rules.bcd").read_bytes()).hexdigest())
