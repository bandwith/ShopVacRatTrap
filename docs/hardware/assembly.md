# Assembly Guide

**Tools:** none. Everything clicks or twists together, without bolts.

Load the [firmware](../software/installation.md) before you start, while the Atom Lite is still off the socket. Leave the power cord unplugged until the end.

!!! note
    These parts have not been test-printed yet. Print three `joint_clip`, the vacuum adapter and the bait station first and try one joint and the socket fit. `cradle_clearance` in `vacuum_adapter_universal.scad` adjusts the socket fit; `unit_clip_wall` and `unit_clip_reach` in `trap_modules.scad` adjust the sensor clips.

## 1. Sensors and display

Stand `trap_body_front` on its entrance end with the cable channel facing away from you. Hold each unit with its cable socket pointing **up**. Hook its lower end behind the two small lips, then press the upper end toward the tube until both side clips snap over it. To remove it, bend one clip outward.

| Position | Unit | Faces |
|----------|------|-------|
| Side with two round windows, lower | ToF | Sensor toward the tube |
| Side with two round windows, upper | TMOS PIR | Sensor toward the tube |
| Solid side, upper | Hub | Three outputs outward |
| Tilted side next to the cable channel | OLED | Screen outward |

Plug both sensors and the display into the hub, in any order. The ToF and TMOS PIR cables go around the outside of the tube.

## 2. Tube

Plug the 100cm cable into the hub input and feed its other end into the opening on the side of the cable channel, toward the rear.

Join the sections in this order, pulling the cable through each channel as you go:

`trap_ramp_entrance` → `trap_body_front` → `bait_station` → `vacuum_adapter_universal`

At each joint, slide the lip into the socket until the flanges meet. Then push three `joint_clip` parts straight in over both flanges, one at each cutout in the rims, until they click. The thicker arm goes toward the hose; the other way round they do not fit.

To open a joint, pull each clip straight out by its two ears. If a clip breaks or gets loose, print a new one.

## 3. Socket

1. Push the Atom Lite onto the socket's pins.
2. Fold the socket's hanging ring flat. Slide the socket into the cradle with its **outlets first**, facing outward, until the latch clicks over the end.
3. Plug the 100cm cable into the Grove port **on the Atom Lite**, not the one on the socket below it.
4. Plug in the power cord, with its switch off.

To take the socket out, unplug everything, push the latch toward the tube and slide the socket back.

## 4. Vacuum

Push the hose onto the step of the adapter that fits: 3 or 2.5 inches inside. A rat gets stuck in a smaller hose, so do not reduce it further. Leave the vacuum unplugged until the [Testing Guide](../software/testing.md) tells you to connect it.

## 5. Bait

With the power off, twist off the bait cap, add bait such as peanut butter, and twist the cap back on until it locks.

<a id="maintenance"></a>
## Maintenance

Switch off and unplug the trap first.

- **After each catch:** empty the canister within a day, with gloves and a mask. With the power back on, set **Capture Count** to 0.
- **Monthly:** wipe the ToF and TMOS PIR windows with a soft cloth, clear debris and check that all plugs are firmly in.
- **Every three months:** test the cord switch and look for chewing, cracks and loose joint clips.
- **Yearly:** check the socket, cord and plugs for damage or heat marks. Replace them if in doubt.
