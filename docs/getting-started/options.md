# Choose Your Options

There is one trap. The standard build is complete, and each option below changes only one thing. You can combine them all, and add them later.

**Standard build:** the parts in the [Bill of Materials](../hardware/bom.md), the printed parts listed there, and the firmware `esphome/rat-trap.yaml`.

| Option | What you gain | Extra parts | Print | Firmware |
|--------|---------------|-------------|-------|----------|
| [No display](#no-display) | $10.95 less, and one part less to find in stock | Leave out the OLED Unit | One `unit_strap` less | No change |
| [Pipe entrance](https://github.com/bandwith/ShopVacRatTrap/blob/main/3d_models/README.md#pipe-entrance) | About 7 hours less printing, and a smoother wall | 9 inches of 2-1/2 inch Schedule 40 PVC pipe | `pipe_collar` and `pipe_foot` instead of `trap_ramp_entrance` | No change |
| [Camera](../hardware/camera.md) | Pictures of what enters the tube, in Home Assistant | Camera and AtomS3 Lite, $26.58 | `bait_station_camera` instead of `bait_station` | `esphome/rat-trap-atoms3-lite.yaml` on the trap, `esphome/rat-trap-camera.yaml` on the camera |
| [Phone alerts](../software/home-assistant.md#alerts) | A message for each catch or fault, and reminders | Home Assistant 2026.12 or newer | No change | No change |
| [Dashboard](../software/home-assistant.md#dashboard) | Status and statistics on a phone or tablet | Home Assistant | No change | No change |

If you are not sure, build the standard trap first.

## No display

Leave the display's seat empty. The light on the Atom Lite still shows the status, and the statistics are on the web page and in Home Assistant. If you add the display later, snap it in, plug it into the hub and restart the trap.

## Not an option

- **The vacuum's limits.** 120V, 8A or less and a 2.5 inch hose, for every build. See [which vacuum you can use](safety.md#vacuum).
- **The tube width**, unless you want to experiment. The standard is 63 mm. Another [width](https://github.com/bandwith/ShopVacRatTrap/blob/main/3d_models/README.md#tube-width-and-length) means new prints of all tube parts, and the pipe entrance no longer fits.
