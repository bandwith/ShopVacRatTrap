# Troubleshooting

Switch the trap off at the cord before you touch cables or reach into the tube.

## The light on the Atom Lite

| Light | Meaning |
|-------|---------|
| Off | No power: check the wall outlet, GFCI, cord switch and power plug |
| Green | Armed |
| Red | Vacuum should be running |
| Blue | Disarmed. If you did not do this, read **Last Fault** on the web page before you press the button to arm |
| Yellow | The relay is stuck, the vacuum is overloading the socket, or a sensor or the power meter does not respond |

## The display

- **Dark:** push its plugs in firmly at the unit and at the hub, then restart the trap. It looks for the display only when it starts.
- **Upside down:** set `display_rotation` in `esphome/packages/display.yaml` to `"270"` and load the firmware again.
- **Last: -** means that nothing was caught yet, or that the trap had no internet time at the last catch.
- **A sensor problem that comes and goes:** unplug the display and restart. They share one cable, so a broken display can disturb the sensors.

## Vacuum keeps running

**Turn off the cord switch.** If the light was green, blue or yellow while the vacuum ran, or **Last Fault** says "Relay stuck", replace the socket. If you did not see the light, test again with a lamp.

## Vacuum does not start

1. The light must be green before you trigger it.
2. The vacuum's own switch must be on, and its plug fully in.
3. If the light turns red but nothing runs, try a lamp. If the lamp works, check the vacuum. If not, the socket's fuse or relay has failed: replace the socket. **Mains Voltage** near 0V, while the controller still runs, points to the fuse.
4. **Last Fault** says "did not start": the relay was on but almost no power was used. Do steps 2 and 3, then press the button to arm the trap again.
5. **Last Fault** says "Restarted during a run": the power was cut, or the starting vacuum pulled the voltage down and restarted the trap. Check the tube, then try another outlet or a smaller vacuum.
6. **Last Fault** says "draws more than 1000 W": the vacuum is too large.

The socket has a small green light of its own. It means that the controller is switching the relay **on**, not that the trap is armed. It cannot show a stuck relay.

## Tube not clear after the run

Switch off at the cord and look for a stuck rodent or debris in the tube. The trap can only see the front body, so check the other sections too. Turn the power back on. If the tube is empty but **Tube Occupied** stays on, set the far bound again: see [Sensor Logic](../hardware/sensor-logic.md). Then press the button to arm the trap.

## Sensors missing

Restart the trap, wait a minute and press **Run Diagnostics**. **Last Fault** then names the ones that never responded. The start-up log should list `0x29`, `0x5A` and, for the display, `0x3C`.

- The cable must be in the Grove port on the Atom Lite, not the one on the socket.
- Reseat the plugs at the hub. Swap cables to find a bad one.
- Errors that come and go: lower `frequency` in `esphome/packages/sensors.yaml` to `50kHz`.

## False positives

- Set the far bound again: see [Sensor Logic](../hardware/sensor-logic.md).
- Keep the trap away from heaters, vents, and direct sun, and out of reach of pets.

## No detection (false negatives)

- Wait for the cooldown, 30 seconds by default, also after switching on or arming.
- Check each signal by itself: distance inside the bounds, IR Presence on.
- Clean the two sensor windows.

## WiFi and Home Assistant

- The trap only uses 2.4GHz WiFi.
- If it cannot connect, it opens its own network, "rat-trap Fallback". Join it to enter new WiFi details.
- Not found in Home Assistant: add an ESPHome device by IP address with your API key.

## Loading firmware

- Take the Atom Lite off the socket first. If it has been on the socket before, it then shows yellow, because the power meter is missing.
- No port shown: use a USB cable that carries data. On Linux, add yourself to the `dialout` group and log in again.
- Update over WiFi fails: load it over USB.

## Still stuck?

[Open an issue](https://github.com/bandwith/ShopVacRatTrap/issues/new) with the log, your ESPHome version and what you changed.
