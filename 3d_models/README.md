# 3D Models

OpenSCAD sources and the STL files made from them. Every part fits a 220 × 220 × 250 mm printer and prints without supports, in the position it has in the file.

> [!NOTE]
> Nobody has printed these parts yet. Start with the [fit test](#fit-test).

## Parts

Print one of each, and nine `joint_clip`. Print a few spare clips too.

| Part | What it is |
|------|------------|
| `trap_ramp_entrance` | Ramp and entrance |
| `trap_body_front` | Body with clips for the sensors, hub and display |
| `bait_station` | Section with the bait port |
| `bait_cap` | Twist-on cap for the bait port |
| `vacuum_adapter_universal` | Hose adapter with the cradle for the Atom Socket |
| `fit_test` | Small test piece, not part of the trap. Print two |
| `joint_clip` | Snap clip for the tube joints, three per joint |
| `bait_station_camera` | Only for the [optional camera](../docs/hardware/camera.md), instead of `bait_station` |

`assembly.scad` shows the whole trap and is not printed. Set `with_camera = true` to see the camera version. `trap_modules.scad` and `helpers.scad` hold the shared sizes and shapes.

The other parts are in the [Bill of Materials](../docs/hardware/bom.md). Continue with the [Assembly Guide](../docs/hardware/assembly.md).

## Print settings

| Setting | Value |
|---------|-------|
| Material | PETG, or ASA in the sun. PLA is too brittle and softens in heat |
| Layer height | 0.2 mm |
| Walls | 4 |
| Infill | 40% |
| Supports | None |
| Brim | 5 to 8 mm for the tube parts |

## Fit test

Print two `fit_test` and one `joint_clip` with the settings you will use for the trap. They have the real joint and a real sensor clip, so a bad fit costs you a small print and not a whole section.

1. Plug one test piece onto the other. They should slide together by hand until the rims meet.
2. Push the clip over both rims, thick arm toward the piece on top (the one whose lip is free). It should click and stay on.
3. Clip a sensor into the inside of a test piece. It should click in and not rattle.

| Problem | Fix |
|---------|-----|
| Tight only at the very bottom edge | The first layer is squashed. Raise the nozzle a little, or set elephant foot compensation (Cura: *Initial Layer Horizontal Expansion*) to about 0.2 mm, as a negative number in Cura |
| Everything is tight | Set XY compensation (Cura: *Horizontal Expansion*) to -0.1 mm, then try -0.2 mm |
| Everything is loose | Set the same value to +0.1 mm |
| The clip is loose but the lip fits | Raise `joint_hook` by 0.2 mm and print only the clip again |
| The clip does not go on | Look for sagging strands in the cutouts under the rim and cut them off. Then lower the bridge speed or raise the fan |
| Parts split between the layers | Print 5 to 10 °C hotter, with less fan, and dry the filament |

Use the same slicer settings for all parts afterwards.

## Cheap or badly calibrated printers

The models allow for this: 0.4 mm gaps, bevels where a squashed first layer would jam, and room for sagging bridges. You can also help:

- Print one large part at a time, so a failure costs one part.
- Use a brim of 5 to 8 mm, a clean bed and no draft, because the tall parts pull at the bed. Cut the brim out of the clip cutouts and the socket.
- Slow down to about 40 mm/s, and 20 mm/s for the first layer.
- Do not scale the parts to make them fit. The bought parts would no longer fit.

## How the parts join

- **Tube sections:** a 9.5 mm lip slides into the next section, and three `joint_clip` parts push over both flanges until they click. If a clip breaks or gets loose, print a new one; the tube sections stay as they are.
- **Bait cap:** push and turn by 30 degrees.
- **Sensors, display and socket:** click in.
- **Cable:** one 1 m Grove cable runs through the channel on top of the tube.

## Change a model

You need OpenSCAD 2019.05 or later. Older versions draw the bait cap wrong without an error.

Most sizes are at the top of `trap_modules.scad`. These adjust the fits:

| Value | File | Changes |
|-------|------|---------|
| `print_tolerance` | `trap_modules.scad` | Gap between printed parts. Rebuild and print all parts after a change |
| `unit_clip_wall`, `unit_clip_reach` | `trap_modules.scad` | Grip of the sensor clips |
| `joint_hook`, `joint_ledge_depth` | `trap_modules.scad` | Grip of the joint clips. Change only `joint_hook` and you only reprint the clips |
| `cradle_clearance` | `vacuum_adapter_universal.scad` | Gap around the Atom Socket |

Then build the STL files and test them:

```bash
python .github/scripts/build.py --build
uv run pytest tests/test_3d_models.py
```

The tests check that each part is one closed solid, stands on the print bed, needs no supports and meets its neighbors.

`.kiro/settings/mcp.json` sets up an optional [OpenSCAD server](https://github.com/robertcoop/openscad-mcp) that lets an AI assistant render and measure the models.
