# Development Setup

## Install

You need [uv](https://docs.astral.sh/uv/getting-started/installation/), and [OpenSCAD](https://openscad.org/downloads.html) if you change the 3D models. uv installs the right Python version by itself.

```bash
git clone https://github.com/YOUR_USERNAME/ShopVacRatTrap.git
cd ShopVacRatTrap
uv sync --group firmware --group docs
uv run prek install
```

Leave out `--group firmware` if you do not build the firmware: it is a large download.

## Where things are

| Folder | Contents |
|--------|----------|
| `3d_models/` | OpenSCAD sources and the STL files made from them |
| `esphome/` | [Firmware](../software/esphome-config.md) |
| `custom_components/` | [Alerts](../software/home-assistant.md#alerts) for Home Assistant |
| `docs/` | This site |
| `.github/scripts/` | STL build |
| `tests/` | Tests for models, parts list, docs and the simulated trap |
| `BOM_*.csv` | Parts lists |

## Checks

GitHub runs these on a pull request when it changes related files. Run the ones that match your change:

```bash
uv run pytest
uv run prek run --all-files        # stage new files first, or they are skipped
uv run --group docs mkdocs build --strict
uv run --group firmware esphome config esphome/rat-trap.yaml
```

After a change to `rat-trap-base.yaml` or `safety.yaml`, simulate the trap. The program runs for about a minute and prints each check:

```bash
uv run --group firmware esphome compile tests/firmware/trap_sim.yaml
tests/firmware/.esphome/build/trap-sim/.pioenvs/trap-sim/program
```

After a change to `custom_components/`, test it with Home Assistant. This needs a recent uv (`uv self update`):

```bash
uv run --no-project --python 3.14 --with pytest-homeassistant==2026.12.4 \
  pytest -c tests/home_assistant/pytest.ini tests/home_assistant
```

The firmware checks need an `esphome/secrets.yaml`, see [Installation](../software/installation.md#2-add-your-secrets).

## Common changes

**A 3D model:** build the STL again and commit it with the source. After a change to `trap_modules.scad` or `helpers.scad`, build all of them by leaving out the file name.

```bash
uv run python .github/scripts/build.py --build 3d_models/bait_cap.scad
```

**A sensor:** add the part to a `BOM_*.csv`.

**An entity name:** Home Assistant builds the entity ID from it, so update the docs too. The tests find IDs that no longer exist.

**A Python package:** use `uv add --group dev <package>` and commit `pyproject.toml` and `uv.lock` together.

**These docs:** `uv run --group docs mkdocs serve` shows a live preview.
