# Troubleshooting

Switch the trap off at the cord before you touch cables or reach into the tube.

## The light on the Atom Lite

| Light | Meaning |
|-------|---------|
| Off | No power: check the wall outlet, GFCI, cord switch and power plug |
| Green | Armed |
| Red | Vacuum should be running |
| Blue | Disarmed. If you did not do this, read **Last Fault** on the web page before you press the button to arm |
| Yellow | The relay is stuck, the vacuum is overloading the socket, or the TMOS PIR unit does not respond |

## Vacuum keeps running

**Turn off the cord switch.** If the light was green, blue or yellow while the vacuum ran, or **Last Fault** says "Relay stuck", replace the socket. If you did not see the light, test again with a lamp.

## Vacuum does not start

1. The light must be green before you trigger it.
2. The vacuum's own switch must be on, and its plug fully in.
3. If the light turns red but nothing runs, try a lamp. If the lamp works, check the vacuum. If not, the socket's fuse or relay has failed: replace the socket.
4. **Last Fault** says "did not start": the relay was on but almost no power was used. Do steps 2 and 3, then press the button to arm the trap again.
5. **Last Fault** says "draws more than 1000 W": the vacuum is too large.

## Tube not clear after the run

Switch off at the cord and look for a stuck rodent or debris in the tube. The trap can only see the front body, so check the other sections too. If the tube is empty but **Tube Occupied** stays on, set the far bound again: see [Sensor Logic](../hardware/sensor-logic.md). Then press the button to arm the trap.

## Sensors missing

Restart the trap, wait a minute and press **Run Diagnostics**. **Last Fault** then names the ones that never responded. The start-up log should list `0x29`, `0x5A` and `0x68`.

- The cable must be in the Grove port on the Atom Lite, not the one on the socket.
- Reseat the plugs at the hub. Swap cables to find a bad one.
- `0x69` instead of `0x68`: flip the small switch on the 6-DoF unit.
- Errors that come and go: lower `frequency` in `rat-trap.yaml` to `50kHz`.

## False positives

- Set the far bound again: see [Sensor Logic](../hardware/sensor-logic.md).
- Raise the vibration threshold in steps of 0.5.
- Keep the trap away from heaters, vents, direct sun and machines that shake.

## No detection (false negatives)

- Wait for the cooldown, 30 seconds by default, also after switching on.
- Check each signal by itself: distance inside the bounds, IR Presence on.
- Lower the vibration threshold, but not below 10.
- Clean the two sensor windows.

## WiFi and Home Assistant

- The trap only uses 2.4GHz WiFi.
- If it cannot connect, it opens its own network, "rat-trap Fallback". Join it to enter new WiFi details.
- Not found in Home Assistant: add an ESPHome device by IP address with your API key.

## Loading firmware

- Take the Atom Lite off the socket first.
- No port shown: use a USB cable that carries data. On Linux, add yourself to the `dialout` group and log in again.
- Update over WiFi fails: load it over USB.

## Still stuck?

[Open an issue](https://github.com/bandwith/ShopVacRatTrap/issues/new) with the log, your ESPHome version and what you changed.
