# 3D Models

OpenSCAD sources and the STL files made from them. Every part fits a 220 × 220 × 250 mm printer and prints without supports, in the position it has in the file.

> [!NOTE]
> Nobody has printed these parts yet. Start with the [fit test](#fit-test).

## Parts

Print one of each, nine `joint_clip` and four `unit_strap`. Print a few spares of both too.

| Part | What it is |
|------|------------|
| `trap_ramp_entrance` | Entrance with a short ramp, then a long straight tube |
| `trap_body_front` | Body with seats for the sensors, hub and display |
| `unit_strap` | Snap strap that holds one sensor, the hub or the display |
| `bait_station` | Section with the bait port |
| `bait_cap` | Twist-on cap for the bait port |
| `vacuum_adapter_universal` | Hose adapter with the cradle for the Atom Socket |
| `fit_test` | Small test piece, not part of the trap. Print two |
| `socket_test` | Small slice of the socket cradle, not part of the trap |
| `joint_clip` | Snap clip for the tube joints, three per joint |
| `bait_station_camera` | Only for the [optional camera](../docs/hardware/camera.md), instead of `bait_station` |
| `pipe_collar`, `pipe_foot` | Only for the [optional pipe entrance](#pipe-entrance), instead of `trap_ramp_entrance` |

`assembly.scad` shows the whole trap and is not printed. Set `with_camera = true` or `with_pipe = true` to see the other versions. `trap_modules.scad` and `helpers.scad` hold the shared sizes and shapes.

The other parts are in the [Bill of Materials](../docs/hardware/bom.md). Continue with the [Assembly Guide](../docs/hardware/assembly.md).

## Print settings

| Setting | Value |
|---------|-------|
| Material | PETG, or ASA in the sun. PLA is too brittle and softens in heat |
| Layer height | 0.28 mm; 0.2 mm for `joint_clip` and `unit_strap` |
| Walls | 3; 4 for `joint_clip` and `unit_strap` |
| Infill | 15%; 100% for `joint_clip` and `unit_strap` |
| Speed | 60 mm/s, outer walls 40 mm/s, first layer and bridges 20 mm/s |
| Supports | None |
| Brim | 5 to 8 mm for the tube parts |

The tube walls are 3.2 mm thick, so three walls from each side fill most of them. More infill only fills the base.

| Part | Time | PETG |
|------|------|------|
| `fit_test`, each | 2 h | 31 g |
| `socket_test` | 0.3 h | 6 g |
| `joint_clip`, each | 0.3 h | 3 g |
| `unit_strap`, each | 0.2 h | 1.5 g |
| `trap_body_front` | 14 h | 210 g |
| `trap_ramp_entrance` | 11.5 h | 213 g |
| `bait_station` | 9 h | 146 g |
| `bait_station_camera`, instead of `bait_station` | 10 h | 154 g |
| `vacuum_adapter_universal` | 8 h | 141 g |
| `bait_cap` | 0.5 h | 8 g |
| `pipe_collar` and `pipe_foot`, instead of `trap_ramp_entrance` | 4.5 h | 83 g |

The trap needs about 45 hours and 750 g of PETG, plus the fit test and spares, so buy **two 1 kg spools**. The numbers are from PrusaSlicer for a basic 220 mm printer with a 0.4 mm nozzle.

## Tube width and length

The tube is **63 mm wide inside**, about as narrow as a large Norway rat allows. Suction only moves a rat that nearly fills the tube; in a wider one the air slips past it. The straight entrance puts the first sensor **263 mm** from the opening. A large rat is then completely inside when the vacuum starts, and cannot hold on with its hind legs outside.

> [!IMPORTANT]
> The width comes from calculations, not from a test. Before you print the large parts, check that your vacuum pulls socks filled with 150, 350 and 500 g of rice through a 63 mm paper tube into its tank.

To try another width, change `tube_id` in `trap_modules.scad` (63 to 78 mm), rebuild and print all tube parts and the fit test again. The joint clips and straps stay the same. Then [set the far bound](../docs/hardware/sensor-logic.md#set-the-far-bound).

## Pipe entrance

A piece of PVC pipe can replace `trap_ramp_entrance`. It saves about 7 hours of printing, and its smooth wall gives a rat less grip. No glue, screws or holes are needed.

1. Get **2-1/2 inch Schedule 40** PVC pipe: 73 mm (2.875 inches) outside, about 63 mm inside. It is less common than 2 and 3 inch pipe, which do not fit.
2. Cut a piece **9 inches (228 mm)** long, with a straight end. Shorter is not safe: the rat must be inside before the first sensor sees it. Scrape off the burrs inside and outside.
3. Print `pipe_foot` first and push it over one end, flat side down. Thin ribs inside are crushed a little, so it should need a firm push. If it is loose or does not go on, change `pipe_od` in `trap_modules.scad` by 0.2 mm.
4. Push the other end into `pipe_collar` until it stops, and join the collar to `trap_body_front` with three clips.

Use it only with the 63 mm tube.

## Fit test

Print two `fit_test`, one `joint_clip` and one `unit_strap` with the settings above. They have the real joint and a real sensor seat, so a bad fit costs you a small print and not a whole section.

Print the clip first, let it cool and measure it with a caliper, above the bottom layer: the back should be **25.4 mm long** and the clip **16 mm** from the back to the tips. If both are too large, set XY compensation to minus half the difference: 0.2 mm too large means -0.1 mm. If only one is off, tighten the belts first.

1. Plug one test piece onto the other. They should slide together by hand until the rims meet.
2. Push the clip over both rims, thick arm toward the piece on top (the one whose lip is free). It should click and stay on.
3. Put a sensor into the seat on the inside of a test piece, cable socket up: lower end first, behind the two lips. It should drop in without force. Snap the strap over it, across the band next to the cable socket.

Then print one `socket_test` and slide the Atom Socket through it, back against the long side. It should move freely with a little play. If it is tight, fix the printer first, or raise `cradle_clearance` in `vacuum_adapter_universal.scad`. The test does not cover the latch at the end of the cradle.

| Problem | Fix |
|---------|-----|
| Tight only at the very bottom edge | The first layer is squashed. Raise the nozzle a little, or set elephant foot compensation (Cura: *Initial Layer Horizontal Expansion*) to about 0.2 mm, as a negative number in Cura |
| Everything is tight | Set XY compensation (Cura: *Horizontal Expansion*) to -0.1 mm, then try -0.2 mm |
| Everything is loose | Set the same value to +0.1 mm |
| A strap is loose or too stiff | Change `strap_hook` by 0.2 mm and print only the straps again |
| The clip is loose but the lip fits | Raise `joint_hook` by 0.2 mm and print only the clip again |
| The clip does not go on | Look for sagging strands in the cutouts under the rim and cut them off. Then lower the bridge speed or raise the fan |
| Parts split between the layers | Print 5 to 10 °C hotter, with less fan, and dry the filament |

Use the same slicer settings for all parts afterwards.

## Cheap or badly calibrated printers

The models allow for this: 0.4 mm gaps, bevels where a squashed first layer would jam, and room for sagging bridges. You can also help:

- Print one large part at a time, so a failure costs one part.
- Use a brim of 5 to 8 mm, a clean bed and no draft, because the tall parts pull at the bed. Cut the brim out of the clip cutouts and the socket.
- If corners curl or walls look rough, print at 40 mm/s. It takes about a quarter longer.
- Do not scale the parts to make them fit. The bought parts would no longer fit.

## How the parts join

- **Tube sections:** a 9.5 mm lip slides into the next section, and three `joint_clip` parts push over both flanges until they click. If a clip breaks or gets loose, print a new one; the tube sections stay as they are.
- **Bait cap:** push and turn by 30 degrees.
- **Sensors, hub and display:** lie loose in rigid seats, and a `unit_strap` snaps over each. If a strap breaks, print a new one. They are not press-fit: that needs a gap exact to about 0.1 mm, and PETG lets go over time.
- **Socket:** slides in and clicks.
- **Cable:** one 1 m Grove cable runs through the channel on top of the tube.

## Change a model

You need OpenSCAD 2019.05 or later. Older versions draw the bait cap wrong without an error.

Most sizes are at the top of `trap_modules.scad`. These adjust the fits:

| Value | File | Changes |
|-------|------|---------|
| `tube_id` | `trap_modules.scad` | [Tube width](#tube-width-and-length) |
| `print_tolerance` | `trap_modules.scad` | Gap between printed parts. Rebuild and print all parts after a change |
| `strap_hook`, `strap_arm` | `trap_modules.scad` | Grip of the sensor straps |
| `joint_hook`, `joint_ledge_depth` | `trap_modules.scad` | Grip of the joint clips. Change only `joint_hook` and you only reprint the clips |
| `cradle_clearance` | `vacuum_adapter_universal.scad` | Gap around the Atom Socket |

Then build the STL files and test them:

```bash
python .github/scripts/build.py --build
uv run pytest tests/test_3d_models.py
```

The tests check that each part is one closed solid, stands on the print bed, needs no supports and meets its neighbors.

`.kiro/settings/mcp.json` sets up an optional [OpenSCAD server](https://github.com/robertcoop/openscad-mcp) that lets an AI assistant render and measure the models.
