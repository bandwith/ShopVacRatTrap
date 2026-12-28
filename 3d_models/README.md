# 3D Models

OpenSCAD sources and the STL files made from them. Every part fits a 220 × 220 × 250 mm printer and prints without supports, in the position it has in the file.

> [!NOTE]
> Nobody has printed these parts yet. Start with the vacuum adapter and the front body, and try the fits.

## Parts

Print one of each.

| Part | What it is |
|------|------------|
| `trap_ramp_entrance` | Ramp and entrance |
| `trap_body_front` | Front body with clips for the sensors and hub |
| `bait_station` | Section with the bait port |
| `bait_cap` | Twist-on cap for the bait port |
| `trap_body_rear` | Rear body |
| `vacuum_adapter_universal` | Hose adapter with the cradle for the Atom Socket |
| `bait_station_camera` | Only for the [optional camera](../docs/hardware/camera.md), instead of `bait_station` |

`assembly.scad` shows the whole trap and is not printed. Set `with_camera = true` to see the camera version. `trap_modules.scad` and `helpers.scad` hold the shared sizes and shapes.

Bolts and other parts are in the [Bill of Materials](../docs/hardware/bom.md). Continue with the [Assembly Guide](../docs/hardware/assembly.md).

## Print settings

| Setting | Value |
|---------|-------|
| Material | PETG, or ASA in the sun. PLA is too brittle and softens in heat |
| Layer height | 0.2 mm |
| Walls | 4 |
| Infill | 40% |
| Supports | None |
| Brim | Recommended for the tube parts |

## How the parts join

- **Tube sections:** a 9.5 mm lip slides into the next section, and four M4×16 bolts with wing nuts hold the flanges together.
- **Bait cap:** push and turn by 30 degrees.
- **Sensors and socket:** click in.
- **Cable:** one 1 m Grove cable runs through the channel on top of the tube.

## Change a model

You need OpenSCAD 2019.05 or later. Older versions draw the bait cap wrong without an error.

Most sizes are at the top of `trap_modules.scad`. These adjust the fits:

| Value | File | Changes |
|-------|------|---------|
| `print_tolerance` | `trap_modules.scad` | Gap between printed parts |
| `unit_clip_wall`, `unit_clip_reach` | `trap_modules.scad` | Grip of the sensor clips |
| `cradle_clearance` | `vacuum_adapter_universal.scad` | Gap around the Atom Socket |

Then build the STL files and test them:

```bash
python .github/scripts/build.py --build
uv run pytest tests/test_3d_models.py
```

The tests check that each part is one closed solid, stands on the print bed, needs no supports and meets its neighbors. Results per part are in [`build_report.md`](build_report.md).

`.kiro/settings/mcp.json` sets up an optional [OpenSCAD server](https://github.com/robertcoop/openscad-mcp) that lets an AI assistant render and measure the models.
