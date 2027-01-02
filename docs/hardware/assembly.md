---
title: Assembly Guide
---

**Tools:** none. All parts click or twist together. The trap has no bolts.

Before you start:

1. Take the Atom Lite off the socket and load the [firmware](../software/installation.md).
2. Keep the power cord unplugged until a step tells you to plug it in.

:::note[Nobody printed these parts yet]
Print the small [fit test](https://github.com/bandwith/ShopVacRatTrap/blob/main/3d_models/README.md#fit-test) first. It includes a small piece to test the socket. To adjust the fit of the socket, change `cradle_clearance` in `vacuum_adapter_universal.scad`. To adjust the sensor straps, change `strap_hook` in `trap_modules.scad`.
:::

## 1. Sensors and display

Put `trap_body_front` on its entrance end. Turn the cable channel away from you. The table shows the position of each unit:

| Position | Unit | Direction |
|----------|------|-----------|
| Side with two round windows, lower | ToF | Sensor toward the tube |
| Side with two round windows, upper | TMOS PIR | Sensor toward the tube |
| Side without windows, upper | Hub | Three outputs outward |
| Tilted side next to the cable channel | OLED | Screen outward |

Do these steps for each unit:

1. Hold the unit with its cable socket **up**.
2. Put the lower end of the unit behind the two small lips. Then lay the unit flat.
3. Put a `unit_strap` across the band just below the cable socket.
4. Push the strap until both hooks click into the sides of the pad.

Then plug both sensors and the display into the hub, in any order. Run the ToF and TMOS PIR cables around the outside of the tube.

To remove a unit, pull its strap off by the two ears.

## 2. Tube

Plug the 100cm cable into the input of the hub. Put its other end into the opening on the side of the cable channel. Push the cable toward the rear.

Join the sections in this order. Pull the cable through each channel before you join the next section:

`trap_ramp_entrance` → `trap_entrance_tube` → `trap_body_front` → `bait_station` → `vacuum_adapter_universal`

If you use the [pipe entrance](https://github.com/bandwith/ShopVacRatTrap/blob/main/3d_models/README.md#pipe-entrance), it replaces `trap_ramp_entrance` and `trap_entrance_tube`. The pipe entrance is the pipe with its collar and foot.

Do these steps at each joint:

1. Slide the lip into the next section until the flanges touch.
2. Put a `joint_clip` at each of the three cutouts in the rims. Turn the thicker arm of the clip toward the hose. The clip does not fit the other way.
3. Push each clip straight in over both flanges until it clicks.

To open a joint, pull each clip straight out by its two ears. If a clip breaks or becomes loose, print a new one.

## 3. Socket

1. Push the Atom Lite onto the pins of the socket.
2. Fold the hanging ring of the socket flat.
3. Point the outlets of the socket outward. Slide the socket into the cradle, with the **outlets first**, until the latch clicks over the end.
4. Plug the 100cm cable into the Grove port **on the Atom Lite**. Do not use the Grove port on the socket below it.
5. Turn off the cord switch. Then plug the power cord into the socket.

To remove the socket, unplug everything. Push the latch toward the tube and slide the socket back.

## 4. Vacuum

Push the 2.5 inch hose onto the adapter. Do not reduce the hose to a smaller size, because a rat gets stuck in a smaller hose.

Keep the vacuum unplugged until the [Testing Guide](../software/testing.md) tells you to connect it.

## 5. Bait

1. Turn off the cord switch and unplug the trap.
2. Twist off the bait cap.
3. Put bait, such as peanut butter, into the cap.
4. Twist the cap on until it locks.

<a id="maintenance"></a>
## Maintenance

:::danger[Turn off the cord switch and unplug the trap first]
An armed trap can start the vacuum at any time.
:::

- **After each capture:** Empty the canister within one day. Wear gloves and a mask. Plug in the trap and turn on the cord switch. Then set **Capture Count** to 0.
- **Every month:** Wipe the ToF and TMOS PIR windows with a soft cloth. Remove debris. Make sure that all plugs are fully in.
- **Every three months:** Test the cord switch. Look for tooth marks, cracks, and loose clips or straps.
- **Every year:** Look for damage or heat marks on the socket, the cord, and the plugs. If you are not sure about a part, replace it.

### Clean the trap

Wear gloves and a mask. Make droppings wet with disinfectant before you wipe them up. Never sweep dry droppings.

- **Bait port:** Twist off the cap. You do not need to open the joints.
- **Ramp, entrance tube, bait station, and vacuum adapter:** Remove the section as described below. Wash it in lukewarm water. Hot water can bend PETG.
- **Front body:** Wipe it with a damp cloth. Before you wash it, remove the sensors, the hub, and the display. Never spray into the tube, because the two sensor windows are open holes.
- **Cutouts for the joint clips:** Use an old toothbrush.

Let everything dry before you put the electronics back.

You cannot fully disinfect printed plastic, because dirt stays between the layers. If a section still smells after you clean it, print a new one. With a spare `bait_station`, you can replace the dirty one immediately and wash it later.

### Remove or replace a section

| Section | Joint clips | Other steps |
|---------|-------------|-------------|
| `trap_ramp_entrance` | 3 | None. No cable runs through it |
| `trap_entrance_tube` | 6 | None. No cable runs through it |
| `trap_body_front` | 6 | Free the cable. Then remove the sensors, the hub, and the display |
| `bait_station` | 6 | Free the cable |
| `vacuum_adapter_universal` | 3 | Remove the hose and the [socket](#3-socket). Then free the cable |

1. Turn off the cord switch and unplug the trap.
2. To free the cable, unplug it from the Atom Lite. Then pull it back out of the channel.
3. Pull out the joint clips by their ears.
4. Pull the sections straight apart, about 1 cm.
5. To put the section back, follow [Tube](#2-tube).
6. If you moved a sensor, do the [tests](../software/testing.md) again.
