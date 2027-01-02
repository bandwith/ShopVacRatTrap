---
title: Choose Your Options
---

There is one trap with one standard build. The standard build is complete. Each option on this page makes one change to it. You can combine all the options, and you can add them later.

The standard build has three parts:

- The items in the [Bill of Materials](../hardware/bom.md)
- The printed parts in the same list
- The firmware `esphome/rat-trap.yaml`

| Option | What you gain | Extra parts | Print | Firmware |
|--------|---------------|-------------|-------|----------|
| [No display](#no-display) | $10.95 less, and one part less to find in stock | Leave out the OLED Unit | One `unit_strap` less | No change |
| [Pipe entrance](https://github.com/bandwith/ShopVacRatTrap/blob/main/3d_models/README.md#pipe-entrance) | About 7 hours less printing, and a smoother wall | 9 inches of 2-1/2 inch Schedule 40 PVC pipe | `pipe_collar` and `pipe_foot` instead of `trap_ramp_entrance` and `trap_entrance_tube`, and three fewer `joint_clip` | No change |
| [Camera](../hardware/camera.md) | Pictures of what enters the tube, in Home Assistant | Camera and AtomS3 Lite, $26.58 | `bait_station_camera` instead of `bait_station` | `esphome/rat-trap-atoms3-lite.yaml` on the trap, `esphome/rat-trap-camera.yaml` on the camera |
| [Phone alerts](../software/home-assistant.md#alerts) | A message for each catch or fault, and reminders | Home Assistant 2026.12 or newer | No change | No change |
| [Dashboard](../software/home-assistant.md#dashboard) | Status and statistics on a phone or tablet | Home Assistant | No change | No change |

If you are not sure, build the standard trap first.

## No display

Leave the seat of the display empty. The light on the Atom Lite still shows the status. The web page and Home Assistant show the statistics.

To add the display later:

1. Turn off the cord switch and unplug the trap.
2. Snap the display into its seat and plug it into the hub.
3. Plug in the trap and turn on the cord switch. The trap looks for the display only when it starts.

## Not an option

- **The limits of the vacuum.** Every build needs a 120V vacuum with 8A or less and a 2.5 inch hose. Read [which vacuum you can use](safety.md#vacuum).
- **The width of the tube**, unless you want to experiment. The standard width is 63 mm. For another [width](https://github.com/bandwith/ShopVacRatTrap/blob/main/3d_models/README.md#tube-width-and-length), you must print all tube parts again. The pipe entrance does not fit another width.
