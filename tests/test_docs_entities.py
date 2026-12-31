"""Entity IDs in the docs must be the ones Home Assistant creates for this firmware."""

import re
from collections.abc import Iterator
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


class _Loader(yaml.SafeLoader):
    """Reads ESPHome's own tags, such as !lambda, as empty values."""


_Loader.add_multi_constructor("!", lambda loader, suffix, node: None)

# ESPHome's sections that become entities in Home Assistant
DOMAINS = {d: d for d in ("sensor", "binary_sensor", "switch", "number", "button", "light")}
DOMAINS |= {"text_sensor": "sensor", "esp32_camera": "camera"}


def _names(node: object) -> Iterator[str | None]:
    """Names of all entities in a section, also nested ones, without the internal ones."""
    if isinstance(node, list):
        for item in node:
            yield from _names(item)
    elif isinstance(node, dict) and not node.get("internal"):
        if "name" in node:
            yield node["name"]
        for value in node.values():
            yield from _names(value)


def _entity_ids(*texts: str) -> set[str]:
    """Home Assistant joins the device's friendly name and the entity name."""
    configs = [yaml.load(text, _Loader) for text in texts]
    device = next(
        name
        for c in configs
        for section in ("substitutions", "esphome")
        if (name := (c.get(section) or {}).get("friendly_name", "$")) and "$" not in name
    )
    return {
        # an entity with "name: None" is called like the device
        f"{DOMAINS[key]}.{_slug(device)}"
        + (f"_{_slug(name)}" if name not in (None, "None") else "")
        for config in configs
        for key, section in config.items()
        if key in DOMAINS
        for name in _names(section)
    }


def _firmware_ids() -> set[str]:
    trap = [ROOT / "esphome/rat-trap.yaml", *(ROOT / "esphome/packages").glob("*.yaml")]
    ids = set()
    for files in (trap, [ROOT / "esphome/rat-trap-camera.yaml"]):
        ids |= _entity_ids(*(f.read_text(encoding="utf-8") for f in files))
    return ids


def test_documented_entities_exist() -> None:
    pattern = r"\b(?:sensor|binary_sensor|switch|number|button|light|camera)\.\w*rat_trap\w*"
    used = {
        entity
        for doc in (ROOT / "docs").rglob("*.md")
        for entity in re.findall(pattern, doc.read_text(encoding="utf-8"))
    }
    assert used
    assert used - _firmware_ids() == set()


def test_internal_entities_and_domains_are_told_apart() -> None:
    config = """
esphome: {friendly_name: Rat Trap}
binary_sensor:
  - {platform: gpio, name: IR Presence}
  - {platform: gpio, name: Hidden, internal: true}
"""
    assert _entity_ids(config) == {"binary_sensor.rat_trap_ir_presence"}


def test_alerts_use_names_of_the_firmware() -> None:
    const = (ROOT / "custom_components/rat_trap/const.py").read_text(encoding="utf-8")
    names = re.findall(r'^[A-Z]+ = \("(\w+)", "(.+)"\)$', const, re.M)
    assert len(names) == 6
    assert {f"{domain}.rat_trap_{_slug(name)}" for domain, name in names} <= _firmware_ids()
