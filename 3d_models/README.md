# 3D Models

This folder contains the OpenSCAD sources and the STL files made from them. Every part fits a printer with a 220 × 220 mm bed and a Z axis that stops at 230 mm, such as an Ender 3 Pro. Print each part in the position it has in the file. No part needs supports.

> [!NOTE]
> Nobody printed these parts yet. Start with the [fit test](#fit-test).

## Parts

Print twelve `joint_clip`, four `unit_strap`, and one of each other trap part. Also print a few spare clips and straps.

| Part | Description |
|------|-------------|
| `trap_ramp_entrance` | Entrance with a short ramp |
| `trap_entrance_tube` | Straight tube between the entrance and the body |
| `trap_body_front` | Body with seats for the sensors, the hub, and the display |
| `unit_strap` | Snap strap that holds one sensor, the hub, or the display |
| `bait_station` | Section with the bait port |
| `bait_cap` | Twist-on cap for the bait port |
| `vacuum_adapter_universal` | Hose adapter with the cradle for the Atom Socket |
| `joint_clip` | Snap clip for the tube joints. Each joint needs three |
| `fit_test` | Small test piece, not a trap part. Print two |
| `socket_test` | Small slice of the socket cradle, not a trap part |
| `bait_station_camera` | Only for the [optional camera](../docs/hardware/camera.md), instead of `bait_station` |
| `pipe_collar`, `pipe_foot` | Only for the [optional pipe entrance](#pipe-entrance), instead of `trap_ramp_entrance` and `trap_entrance_tube` |

`assembly.scad` shows the whole trap. Do not print it. Set `with_camera = true` or `with_pipe = true` to see the other versions. `trap_modules.scad` and `helpers.scad` contain the shared sizes and shapes.

The [Bill of Materials](../docs/hardware/bom.md) lists the parts to buy. After you print, follow the [Assembly Guide](../docs/hardware/assembly.md).

## Print settings

| Setting | Value |
|---------|-------|
| Material | PETG, or ASA in the sun. PLA+ can do for a trap in a cool room, but it is more brittle and softens in heat |
| Layer height | 0.28 mm; 0.2 mm for `joint_clip` and `unit_strap` |
| Walls | 3; 4 for `joint_clip` and `unit_strap` |
| Infill | 15%; 100% for `joint_clip` and `unit_strap` |
| Speed | 60 mm/s, outer walls 40 mm/s, first layer and bridges 20 mm/s |
| Supports | None |
| Brim | 5 to 8 mm for the tube parts |

The tube walls are 3.2 mm thick. Three printed walls from each side fill most of that thickness. More infill makes only the base stronger.

| Part | Time | PETG |
|------|------|------|
| `fit_test`, each | 2 h | 31 g |
| `socket_test` | 0.3 h | 6 g |
| `joint_clip`, each | 0.3 h | 3 g |
| `unit_strap`, each | 0.2 h | 1.5 g |
| `trap_body_front` | 14 h | 210 g |
| `trap_ramp_entrance` and `trap_entrance_tube`, together | 11.5 h | 213 g |
| `bait_station` | 9 h | 146 g |
| `bait_station_camera`, instead of `bait_station` | 10 h | 154 g |
| `vacuum_adapter_universal` | 8 h | 141 g |
| `bait_cap` | 0.5 h | 8 g |
| `pipe_collar` and `pipe_foot`, instead of `trap_ramp_entrance` and `trap_entrance_tube` | 4.5 h | 83 g |

The trap needs about 45 hours and 750 g of PETG. You also print the fit test and spares, so buy **two 1 kg spools**. PrusaSlicer calculated these numbers for a basic 220 mm printer with a 0.4 mm nozzle. The numbers for the two entrance parts come from the old entrance, which was one part. The extra joint adds a little time and material.

## Tube width and length

The tube is **63 mm wide inside**. This is about the smallest width that a large Norway rat fits through. The vacuum can move a rat only if the rat nearly fills the tube. In a wider tube, the air flows past the rat.

The first sensor is **263 mm** from the opening. When the vacuum starts, even a large rat is completely inside. It cannot hold on to the outside with its hind legs.

> [!IMPORTANT]
> The width comes from calculations, not from a test. Do this test before you print the large parts:
>
> 1. Make a paper tube that is 63 mm wide inside.
> 2. Fill three socks with 150, 350, and 500 g of rice.
> 3. Make sure that your vacuum pulls each sock through the tube and into its tank.

To try another width:

1. Change `tube_id` in `trap_modules.scad` to a value from 63 to 78 mm.
2. Build the STL files again.
3. Print the fit test and all tube parts again. The joint clips and straps stay the same.
4. [Set the far bound](../docs/hardware/sensor-logic.md#set-the-far-bound).

## Pipe entrance

A piece of PVC pipe can replace `trap_ramp_entrance` and `trap_entrance_tube`. The pipe saves about 7 hours of print time. Its smooth wall also gives a rat less grip. You need no glue, screws, or holes. Use the pipe only with the 63 mm tube.

1. Get **2-1/2 inch Schedule 40** PVC pipe. It is 73 mm (2.875 inches) wide outside and about 63 mm wide inside. This size is less common than 2 and 3 inch pipe, which do not fit.
2. Cut a piece **9 inches (228 mm)** long, with a straight end. Do not make it shorter, because the rat must be inside before the first sensor detects it.
3. Remove the burrs from the inside and the outside.
4. Print `pipe_foot` and push it over one end of the pipe, with the flat side down. You need to push firmly, because the pipe crushes the thin ribs inside the foot.
5. If the foot is loose or does not go on, change `pipe_od` in `trap_modules.scad` by 0.2 mm. Then build and print the foot again.
6. Print `pipe_collar`. Push the other end of the pipe into the collar until it stops.
7. Join the collar to `trap_body_front` with three clips.

## Fit test

The fit test has the real joint and a real sensor seat. If the fit is bad, you lose a small print and not a whole section.

Print two `fit_test`, one `joint_clip`, and one `unit_strap` with the settings above.

### Measure the clip

1. Print the clip first and let it cool.
2. Measure it with a caliper, above the bottom layer. The back is **25.4 mm long**. The distance from the back to the tips is **16 mm**.
3. If both sizes are too large, set the XY compensation to minus half the difference. For example, use -0.1 mm for a clip that is 0.2 mm too large.
4. If only one size is wrong, tighten the belts of the printer first.

### Test the joint and the seat

1. Plug one test piece onto the other. They must slide together by hand until the rims touch.
2. Push the clip over both rims. Turn the thick arm toward the piece on top, which is the piece with the free lip. The clip must click and stay on.
3. Put a sensor into the seat on the inside of a test piece, with its cable socket up. Put the lower end behind the two lips first. The sensor must go in without force.
4. Snap the strap over the sensor, across the band next to the cable socket.

### Test the socket

Print one `socket_test`. Slide the Atom Socket through it, with its back against the long side. The socket must move freely with a little play.

If the socket is tight, correct the printer settings first. If it is still tight, increase `cradle_clearance` in `vacuum_adapter_universal.scad`. This test does not include the latch at the end of the cradle.

### Correct the fit

| Problem | Correction |
|---------|------------|
| Parts are tight only at the bottom edge | The nozzle squashes the first layer. Raise the nozzle a little, or set the elephant foot compensation to about 0.2 mm. In Cura, this setting is *Initial Layer Horizontal Expansion* and needs a negative number |
| All parts are tight | Set the XY compensation (Cura: *Horizontal Expansion*) to -0.1 mm. If this is not enough, use -0.2 mm |
| All parts are loose | Set the XY compensation to +0.1 mm |
| A strap is loose or too stiff | Change `strap_hook` by 0.2 mm. Print only the straps again |
| The clip is loose but the lip fits | Increase `joint_hook` by 0.2 mm. Print only the clip again |
| The clip does not go on | Look for loose strands in the cutouts under the rim and cut them off. Then decrease the bridge speed or increase the fan speed |
| Parts split between the layers | Print 5 to 10 °C hotter, with less fan. Dry the filament |

Use the same slicer settings for all parts after the test.

## Cheap or badly calibrated printers

The models have 0.4 mm gaps, bevels at the first layer, and extra space below the bridges. These help a printer that is not exact. You can also do this:

- Print one large part at a time. If a print fails, you lose only one part.
- Use a brim of 5 to 8 mm and a clean bed. Keep the printer away from drafts, because the tall parts pull at the bed.
- Cut the brim out of the clip cutouts and the socket after you print.
- If corners lift or walls look rough, print at 40 mm/s. The print then takes about 25% longer.
- Do not scale the parts to make them fit. If you do, the parts that you bought do not fit.

## How the parts join

- **Tube sections:** A 9.5 mm lip slides into the next section. Three `joint_clip` parts click over both flanges. If a clip breaks or becomes loose, print a new clip. You do not need to print the tube section again.
- **Bait cap:** Push the cap in and turn it by 30 degrees.
- **Sensors, hub, and display:** Each unit lies in a rigid seat, and a `unit_strap` snaps over it. If a strap breaks, print a new one. We do not use a press fit. A press fit needs a gap that is exact to about 0.1 mm, and PETG becomes loose over time.
- **Socket:** The socket slides in and clicks.
- **Cable:** One 1 m Grove cable runs through the channel on top of the tube.

## Change a model

You need OpenSCAD 2019.05 or later. Older versions draw the bait cap incorrectly and show no error.

Most sizes are at the top of `trap_modules.scad`. These values adjust the fits:

| Value | File | What it changes |
|-------|------|-----------------|
| `tube_id` | `trap_modules.scad` | [Tube width](#tube-width-and-length) |
| `print_tolerance` | `trap_modules.scad` | Gap between printed parts. Build and print all parts again after a change |
| `strap_hook`, `strap_arm` | `trap_modules.scad` | Grip of the sensor straps |
| `joint_hook`, `joint_ledge_depth` | `trap_modules.scad` | Grip of the joint clips. If you change only `joint_hook`, print only the clips again |
| `cradle_clearance` | `vacuum_adapter_universal.scad` | Gap around the Atom Socket |

Then build the STL files and test them:

```bash
python .github/scripts/build.py --build
uv run pytest tests/test_3d_models.py
```

The tests make sure that each part is one closed solid, stands on the print bed, and needs no supports. They also make sure that each part meets its neighbors.

`.kiro/settings/mcp.json` sets up an optional [OpenSCAD server](https://github.com/robertcoop/openscad-mcp). With this server, an AI assistant can render and measure the models.
