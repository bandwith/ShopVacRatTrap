"""Entity IDs in the docs must be the ones Home Assistant creates for this firmware."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


def _entity_ids() -> set[str]:
    """Home Assistant joins the device's friendly name and the entity name."""
    ids = set()
    trap = [ROOT / "esphome/rat-trap.yaml", *(ROOT / "esphome/packages").glob("*.yaml")]
    for files in (trap, [ROOT / "esphome/rat-trap-camera.yaml"]):
        text = "\n".join(f.read_text(encoding="utf-8") for f in files)
        device = _slug(re.search(r"^  friendly_name: (\w[^#\n]*)", text, re.MULTILINE).group(1))
        ids.add(device)  # an entity with "name: None"
        ids |= {
            f"{device}_{_slug(n)}" for n in re.findall(r"^\s+(?:- )?name: (\w[^#\n]*)", text, re.M)
        }
    return ids


def test_documented_entities_exist() -> None:
    pattern = r"\b(?:sensor|binary_sensor|switch|number|button|light|camera)\.(\w*rat_trap\w*)"
    used = {
        entity
        for doc in (ROOT / "docs").rglob("*.md")
        for entity in re.findall(pattern, doc.read_text(encoding="utf-8"))
    }
    assert used
    assert used - _entity_ids() == set()


def test_alerts_use_names_of_the_firmware() -> None:
    const = (ROOT / "custom_components/rat_trap/const.py").read_text(encoding="utf-8")
    names = re.findall(r'^[A-Z]+ = \("\w+", "(.+)"\)$', const, re.M)
    assert len(names) == 6
    assert {f"rat_trap_{_slug(name)}" for name in names} <= _entity_ids()
