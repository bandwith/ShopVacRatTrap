# Assembly Guide

**Tools:** none. Everything clicks or twists together, without bolts.

Load the [firmware](../software/installation.md) before you start, while the Atom Lite is still off the socket. Leave the power cord unplugged until the end.

!!! note
    These parts have not been test-printed yet. Print the small [fit test](https://github.com/bandwith/ShopVacRatTrap/blob/main/3d_models/README.md#fit-test) first. It also has a small piece to try the socket. `cradle_clearance` in `vacuum_adapter_universal.scad` adjusts the socket fit; `strap_hook` in `trap_modules.scad` adjusts the sensor straps.

## 1. Sensors and display

Stand `trap_body_front` on its entrance end with the cable channel facing away from you. Hold each unit with its cable socket pointing **up**. Hook its lower end behind the two small lips and lay it flat. Then snap a `unit_strap` over it, across the band just below its cable socket, until both hooks click into the sides of the pad. To remove it, pull the strap off by its two ears.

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

If you use the [pipe entrance](https://github.com/bandwith/ShopVacRatTrap/blob/main/3d_models/README.md#pipe-entrance), the pipe with its collar and foot takes the place of `trap_ramp_entrance`.

At each joint, slide the lip into the socket until the flanges meet. Then push three `joint_clip` parts straight in over both flanges, one at each cutout in the rims, until they click. The thicker arm goes toward the hose; the other way round they do not fit.

To open a joint, pull each clip straight out by its two ears. If a clip breaks or gets loose, print a new one.

## 3. Socket

1. Push the Atom Lite onto the socket's pins.
2. Fold the socket's hanging ring flat. Slide the socket into the cradle with its **outlets first**, facing outward, until the latch clicks over the end.
3. Plug the 100cm cable into the Grove port **on the Atom Lite**, not the one on the socket below it.
4. Plug in the power cord, with its switch off.

To take the socket out, unplug everything, push the latch toward the tube and slide the socket back.

## 4. Vacuum

Push the 2.5 inch hose onto the adapter. A rat gets stuck in a smaller hose, so do not reduce it. Leave the vacuum unplugged until the [Testing Guide](../software/testing.md) tells you to connect it.

## 5. Bait

With the power off, twist off the bait cap, add bait such as peanut butter, and twist the cap back on until it locks.

<a id="maintenance"></a>
## Maintenance

Switch off and unplug the trap first.

- **After each catch:** empty the canister within a day, with gloves and a mask. With the power back on, set **Capture Count** to 0.
- **Monthly:** wipe the ToF and TMOS PIR windows with a soft cloth, clear debris and check that all plugs are firmly in.
- **Every three months:** test the cord switch and look for chewing, cracks and loose clips or straps.
- **Yearly:** check the socket, cord and plugs for damage or heat marks. Replace them if in doubt.

### Clean the trap

Wear gloves and a mask. Wet droppings with disinfectant before you wipe them up, and never sweep them dry.

- **Bait port:** twist off the cap. The joints stay closed.
- **Ramp, bait station and hose adapter:** take them off as below and wash them in lukewarm water. Hot water can warp PETG.
- **Front body:** wipe it with a damp cloth. Take off the sensors, hub and display before you wash it. Never spray into the tube: the two sensor windows are open holes.
- **Cutouts for the joint clips:** use an old toothbrush.

Let everything dry before you put the electronics back. Printed plastic is hard to disinfect fully, because dirt settles between the layers. If a section keeps smelling, print a new one. A spare `bait_station` lets you swap it and wash the other one later.

### Take off or replace a section

| Section | Joint clips | Also |
|---------|-------------|------|
| `trap_ramp_entrance` | 3 | Nothing, no cable runs through it |
| `trap_body_front` | 6 | Free the cable, then take off the sensors, hub and display |
| `bait_station` | 6 | Free the cable |
| `vacuum_adapter_universal` | 3 | Pull off the hose, take out the [socket](#3-socket) and free the cable |

1. Switch off and unplug the trap.
2. To free the cable, unplug it from the Atom Lite and pull it back out of the channel.
3. Pull out the joint clips by their ears and pull the sections straight apart, about 1 cm.
4. Put it back together as in [Tube](#2-tube), then run the [tests](../software/testing.md) again if you moved a sensor.
