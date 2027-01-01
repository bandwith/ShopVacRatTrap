---
title: Development Setup
---

## Install

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs the correct Python version by itself.
2. If you want to change the 3D models, install [OpenSCAD](https://openscad.org/downloads.html).
3. Run these commands:

```bash
git clone https://github.com/YOUR_USERNAME/ShopVacRatTrap.git
cd ShopVacRatTrap
uv sync --group firmware
uv run prek install
```

If you do not build the firmware, leave out `--group firmware`, because it is a large download.

`uv sync` does not work on a Mac with an Intel processor. To build the firmware on an Intel Mac, use the ESPHome Device Builder app in Home Assistant.

## Where things are

| Folder | Contents |
|--------|----------|
| `3d_models/` | OpenSCAD sources and the STL files made from them |
| `esphome/` | [Firmware](../software/esphome-config.md) |
| `custom_components/` | [Alerts](../software/home-assistant.md#alerts) for Home Assistant |
| `docs/` | The guides on this site |
| `website/` | The [Starlight](https://starlight.astro.build) setup that makes this site from `docs/` |
| `.github/scripts/` | The script that builds the STL files |
| `tests/` | Tests for the models, the parts list, the guides, and the simulated trap |
| `BOM_*.csv` | Parts lists |

## Checks

GitHub runs these checks on a pull request that changes related files. Run the checks that match your change:

```bash
uv run pytest
uv run prek run --all-files        # stage new files first, or they are skipped
uv run --group firmware esphome config esphome/rat-trap.yaml
```

The firmware checks need the file `esphome/secrets.yaml`. The [Installation Guide](../software/installation.md#2-add-your-secrets) shows how to create it.

**After a change to `rat-trap-base.yaml` or `safety.yaml`**, simulate the trap. The program runs for about one minute and prints each check:

```bash
uv run --group firmware esphome compile tests/firmware/trap_sim.yaml
tests/firmware/.esphome/build/trap-sim/.pioenvs/trap-sim/program
```

**After a change to `custom_components/`**, test it with Home Assistant. This test needs a recent version of uv (`uv self update`):

```bash
uv run --no-project --python 3.14 --with pytest-homeassistant==2026.12.4 \
  pytest -c tests/home_assistant/pytest.ini tests/home_assistant
```

## Common changes

**A 3D model:** Build the STL file again and commit it with the source. After a change to `trap_modules.scad` or `helpers.scad`, build all parts. To do this, leave out the file name.

```bash
uv run python .github/scripts/build.py --build 3d_models/bait_cap.scad
```

**A sensor:** Add the part to a `BOM_*.csv` file.

**An entity name:** Update the guides too, because Home Assistant makes the entity ID from the name. The tests find entity IDs that do not exist.

**A Python package:** Run `uv add --group dev <package>`. Commit `pyproject.toml` and `uv.lock` together.

**The guides:** You need Node 26 or higher. This command shows a live preview:

```bash
cd website
npm install
npm run dev
```

Before you commit, build the site and check it. The check opens each page in a browser. It looks for accessibility errors and broken links:

```bash
npx playwright install --only-shell chromium   # only the first time
npm run build
npm run check
```

**A new page:** Add it to `sidebar` in `website/astro.config.mjs`.

**The wiring diagram:** Change `docs/diagrams/system_wiring.mmd`. Then, from the top folder of the repository, make the picture again and update the cable list on the same page:

```bash
npx @mermaid-js/mermaid-cli -t neutral -b white \
  -i docs/diagrams/system_wiring.mmd -o docs/images/wiring.svg
```
