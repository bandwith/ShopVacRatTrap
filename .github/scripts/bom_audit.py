#!/usr/bin/env python3
"""Offline orderability audit for the ShopVac Rat Trap BOM.

One interface, ``audit(bom_rows, esphome_dir)``, answers "can a builder order
every electrical part this firmware needs, from the SKUs in the BOM?" without
touching the network. It runs on PRs via pytest.

Checks:

* ``firmware-coverage``: every hardware driver the ESPHome configs load maps to
  at least one BOM row (by manufacturer part number).
* ``unclassified-driver``: every driver/top-level key found in the ESPHome
  configs is classified as hardware or software, so new drivers can't slip in
  without a sourcing decision.
* ``sku-format``: every distributor part number has the shape that
  distributor's cart upload accepts (e.g. Mouser ``NNN-...``).
* ``single-distributor``: every row is orderable from the primary distributor,
  so the whole build fits in one cart.

Known, ticketed gaps live in ``KNOWN_GAPS`` and are reported as ``waived``.
The pytest suite asserts the waiver list matches reality exactly, so fixing a
gap forces deleting its waiver (a ratchet), and a new gap fails CI.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass
from pathlib import Path

PRIMARY_DISTRIBUTOR = "M5Stack"

# ESPHome driver (top-level key or ``platform:`` value) -> (manufacturer,
# manufacturer part number) tuples in the BOM that satisfy it. Any one pair
# being present is enough.
HARDWARE_DRIVERS: dict[str, frozenset[tuple[str, str]]] = {
    "esp32": frozenset({("M5Stack", "K055")}),  # Atom Lite, in the Atom Socket kit
    "esp32_rmt_led_strip": frozenset({("M5Stack", "K055")}),
    "uart": frozenset({("M5Stack", "K055")}),  # power meter
    "hlw8032": frozenset({("M5Stack", "K055")}),
    "vl53l0x": frozenset({("M5Stack", "U010")}),
    "sths34pf80": frozenset({("M5Stack", "U185")}),
    "bmi270": frozenset({("M5Stack", "U228")}),
    "esp32_camera": frozenset({("M5Stack", "U174-B")}),
    "psram": frozenset({("M5Stack", "U174-B"), ("M5Stack", "C126-V1B")}),
    "mipi_spi": frozenset({("M5Stack", "C126-V1B")}),  # screen of the AtomS3R
}

# Drivers/keys with no part to order: ESPHome core, logical sensors, buses
# (the bus itself is on the MCU), and derived/virtual entities.
SOFTWARE_DRIVERS: frozenset[str] = frozenset(
    {
        # top-level core / containers
        "esphome",
        "api",
        "ota",
        "logger",
        "wifi",
        "captive_portal",
        "web_server",
        "packages",
        "substitutions",
        "external_components",
        "globals",
        "script",
        "interval",
        "font",
        "i2c",
        "sensor",
        "binary_sensor",
        "text_sensor",
        "switch",
        "button",
        "number",
        "light",
        "output",
        "display",
        "spi",
        "image",
        "online_image",
        "http_request",
        "esp32_ble_tracker",
        "bluetooth_proxy",
        "motion",  # container for the bmi270 hub and its derived entities
        # platforms
        "template",
        "gpio",  # pin binding; physical parts are covered by the pin audit
        "restart",
        "uptime",
        "version",
        "wifi_info",
        "wifi_signal",
        "status",
        "copy",
    }
)

# Accepted gaps. Key: (check, subject). Value: reason.
KNOWN_GAPS: dict[tuple[str, str], str] = {
    ("single-distributor", "SW1"): "switched power cord: M5Stack does not sell one",
}

SKU_PATTERNS: dict[str, re.Pattern[str]] = {
    "Mouser": re.compile(r"^\d{2,3}-\S+$"),
    "DigiKey": re.compile(r"^\S+-ND$"),
}

_TOP_LEVEL_KEY = re.compile(r"^([a-z0-9_]+):", re.MULTILINE)
_PLATFORM = re.compile(r"^\s*(?:-\s*)?platform:\s*([a-z0-9_]+)", re.MULTILINE)


@dataclass(frozen=True)
class Finding:
    """One audit result. ``waived`` findings are known, ticketed gaps."""

    check: str
    subject: str
    message: str
    waived: bool = False

    def __str__(self) -> str:
        tag = "WAIVED" if self.waived else "FAIL"
        return f"[{tag}] {self.check}: {self.subject}: {self.message}"


def load_bom(path: Path) -> list[dict[str, str]]:
    """Read BOM rows as dicts keyed by the CSV header."""
    with path.open(newline="", encoding="utf-8") as fh:
        return [{k: (v or "").strip() for k, v in row.items()} for row in csv.DictReader(fh)]


def firmware_drivers(esphome_dir: Path) -> dict[str, set[str]]:
    """Map each ESPHome driver/top-level key to the files that use it.

    Scans text rather than parsing YAML because ESPHome tags (``!include``,
    ``!secret``, ``!lambda``) aren't loadable by a plain YAML loader, and the
    two patterns we need are unambiguous at the line level.
    """
    found: dict[str, set[str]] = {}
    for path in sorted(esphome_dir.rglob("*.yaml")):
        rel = path.relative_to(esphome_dir).as_posix()
        if path.name.startswith("secrets") or rel.startswith(".esphome/"):  # build cache
            continue
        text = path.read_text(encoding="utf-8")
        for pattern in (_TOP_LEVEL_KEY, _PLATFORM):
            for name in pattern.findall(text):
                found.setdefault(name, set()).add(rel)
    return found


def _waive(check: str, subject: str, message: str) -> Finding:
    return Finding(check, subject, message, waived=(check, subject) in KNOWN_GAPS)


def audit(bom_rows: list[dict[str, str]], esphome_dir: Path) -> list[Finding]:
    """Return every orderability finding for this BOM against this firmware."""
    findings: list[Finding] = []
    bom_parts = {
        (row.get("Manufacturer", ""), row.get("Manufacturer Part Number", "")) for row in bom_rows
    }

    for driver, files in sorted(firmware_drivers(esphome_dir).items()):
        where = ", ".join(sorted(files))
        if driver in HARDWARE_DRIVERS:
            wanted = HARDWARE_DRIVERS[driver]
            if not wanted & bom_parts:
                need = ", ".join(f"{mfr} {mpn}" for mfr, mpn in sorted(wanted)) or "no part chosen"
                findings.append(
                    _waive(
                        "firmware-coverage",
                        driver,
                        f"used in {where} but no BOM row provides it (expected: {need})",
                    )
                )
        elif driver not in SOFTWARE_DRIVERS:
            findings.append(
                _waive(
                    "unclassified-driver",
                    driver,
                    f"used in {where}; add it to HARDWARE_DRIVERS or SOFTWARE_DRIVERS",
                )
            )

    for row in bom_rows:
        ref = row.get("Reference Designator") or row.get("Manufacturer Part Number", "?")
        mpn = row.get("Manufacturer Part Number", "")
        dist = row.get("Distributor", "")
        sku = row.get("Distributor Part Number", "")
        if dist != PRIMARY_DISTRIBUTOR:
            findings.append(
                _waive(
                    "single-distributor",
                    ref,
                    f"sourced from {dist or 'nobody'}; every part should be in the "
                    f"{PRIMARY_DISTRIBUTOR} cart",
                )
            )
        pattern = SKU_PATTERNS.get(dist)
        if pattern and not pattern.match(sku):
            findings.append(
                _waive("sku-format", ref, f"{dist} SKU {sku!r} doesn't match {pattern.pattern}")
            )
        elif dist == "Mouser" and sku:
            norm_mpn = re.sub(r"[^A-Za-z0-9]", "", mpn).lower()
            norm_suffix = re.sub(r"[^A-Za-z0-9]", "", sku.partition("-")[2]).lower()
            if not norm_mpn or norm_mpn not in norm_suffix:
                findings.append(
                    _waive(
                        "sku-format",
                        ref,
                        f"Mouser SKU {sku!r} does not embed normalized MPN {mpn!r}",
                    )
                )
    return findings


def main(argv: list[str] | None = None) -> int:
    """CLI entry point: print findings, exit non-zero on any unwaived one."""
    root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--bom", type=Path, nargs="+", default=sorted(root.glob("BOM_*.csv")))
    parser.add_argument("--esphome", type=Path, default=root / "esphome")
    args = parser.parse_args(argv)

    findings = audit([row for path in args.bom for row in load_bom(path)], args.esphome)
    for finding in findings:
        print(finding)
    failures = [f for f in findings if not f.waived]
    print(f"{len(failures)} failure(s), {len(findings) - len(failures)} waived")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
