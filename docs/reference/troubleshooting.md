---
title: Troubleshooting
---

:::danger[Turn off the cord switch and unplug the trap before you touch it]
Do this before you touch the cables or reach into the tube.
:::

## The light on the Atom Lite

| Light | Meaning |
|-------|---------|
| Off | The trap has no power. Look at the wall outlet, the GFCI, the cord switch, and the power plug |
| Green | The trap is armed |
| Red | The trap turned the vacuum on |
| Blue | The trap is disarmed. If you did not disarm it, read **Last Fault** on the web page before you arm the trap |
| Yellow | The relay is stuck, the vacuum draws too much power, or a sensor or the power meter does not answer |

## The display

- **The display is dark:** Push its plugs in firmly at the unit and at the hub. Then restart the trap. The trap looks for the display only when it starts.
- **The text is upside down:** Set `display_rotation` in `esphome/packages/display.yaml` to `"270"`. Then load the firmware again.
- **The display shows "Last: -":** The trap has no captures yet, or it did not know the time at the last capture. It gets the time from the internet.
- **A sensor problem comes and goes:** Unplug the display and restart the trap. The display and the sensors share one cable, so a broken display can disturb the sensors.

## Vacuum keeps running

**Turn off the cord switch.** Then remember the color of the light while the vacuum was on:

- If the light was green, blue, or yellow, replace the socket.
- If **Last Fault** shows "Relay stuck", replace the socket.
- If you did not see the light, unplug the vacuum and test the trap with a lamp.

## Vacuum does not start

1. Make sure that the light is green before you start a run.
2. Make sure that the vacuum's own switch is on and its plug is fully in.
3. If the light turns red but the vacuum does not run, use a lamp instead of the vacuum:
    - If the lamp works, the vacuum has a problem.
    - If the lamp does not work, the fuse or the relay in the socket is broken. Replace the socket.
    - If **Mains Voltage** is near 0V while the controller runs, the fuse is probably broken.

**Last Fault** gives you more information:

- **"Vacuum did not start":** The relay was on, but the vacuum used almost no power. Do steps 2 and 3. Then arm the trap again.
- **"Restarted during a run":** The power failed, or the start of the vacuum pulled the voltage down and restarted the trap. Look into the tube. Then try another outlet or a smaller vacuum.
- **"Vacuum draws more than 1000 W":** The vacuum is too large. Use a smaller one.

The socket has its own small green light. That light means that the controller turned the relay **on**. It does not mean that the trap is armed, and it cannot show a stuck relay.

## Tube not clear after the run

1. Turn off the cord switch and unplug the trap.
2. Look for a rodent or debris in the tube. Look into all sections, because the sensors see only the front body.
3. Plug in the trap and turn on the cord switch.
4. If the tube is empty but **Tube Occupied** stays on, [set the far bound](../hardware/sensor-logic.md#set-the-far-bound) again.
5. Press the button on the Atom Lite to arm the trap.

## Sensors missing

1. Restart the trap and wait one minute.
2. Press **Run Diagnostics**. **Last Fault** names the units that do not answer.
3. Read the start-up log. The [Installation Guide](../software/installation.md#4-check-the-sensors) shows how. It lists `0x29` and `0x5A` for the sensors, and `0x3C` for the display.
4. Turn off the cord switch and unplug the trap. Make sure that the cable is in the Grove port on the Atom Lite, not in the port on the socket.
5. Unplug the cables at the hub and plug them in again. To find a bad cable, swap the cables.

If the errors come and go, change `frequency` in `esphome/packages/sensors.yaml` to `50kHz`. Then load the firmware again.

## False positives

The vacuum starts, but there is no rodent.

- [Set the far bound](../hardware/sensor-logic.md#set-the-far-bound) again.
- Move the trap away from heaters, vents, and direct sun.
- Keep pets away from the trap.

## No detection (false negatives)

A rodent is in the tube, but the vacuum does not start.

- Wait for the cooldown (default 30 seconds). It also starts when you turn on the power or arm the trap.
- Test each signal separately. **ToF Distance** must be below the far bound, and **IR Presence** must be on.
- Clean the two sensor windows.

## WiFi and Home Assistant

- The trap uses only 2.4GHz WiFi.
- If the trap cannot connect, it opens its own network, "rat-trap Fallback". Join that network to enter new WiFi settings.
- If Home Assistant does not find the trap, add an ESPHome device with the IP address and your API key.

## Loading firmware

- Take the Atom Lite off the socket first. If the light then turns yellow, this is normal, because the power meter is missing.
- If the command shows no port, use a USB cable that carries data. On Linux, also add yourself to the `dialout` group and log in again.
- If an update over WiFi fails, load the firmware over USB.

## Still stuck?

[Open an issue](https://github.com/bandwith/ShopVacRatTrap/issues/new). Include the log, your ESPHome version, and what you changed.
