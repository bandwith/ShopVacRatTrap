# FAQ

## Before you build

### How much does it cost?

About $68 in parts, plus shipping, filament and a shop vacuum. The [optional camera](../hardware/camera.md) adds about $27.

### Do I need to solder, code or wire mains?

No. Every part plugs in or clicks in, without bolts. For the firmware you fill in one file and run one command.

### Is it safe?

You never touch mains wiring, and the switch on the power cord cuts everything. Still, this is a hobby design without a safety certification, and it has not been tried on hardware yet. Read the [Safety Guidelines](../getting-started/safety.md).

### Which vacuum can I use?

A **120V vacuum with 8A or less on the label**, a two-prong plug, a switch that stays on and a 2.5 inch hose. Many large shop vacuums draw 10-12A and must not be used. See [which vacuum you can use](../getting-started/safety.md#vacuum).

### Does it work on 230V?

No. This version of the Atom Socket is for 100-120V.

### Can I use other parts?

See [Component Sourcing](../hardware/sourcing.md#possible-substitutes). M5Stack parts are also sold by Mouser, DigiKey and others. Never replace the socket with a bare relay. Other sensor boards with the same chips work but may not fit the clips.

### Is it humane?

Not known. The vacuum can hurt or kill the animal, and one left in the canister suffers. Check the trap often, and check your local rules on trapping, killing and releasing animals.

## Using it

### Does it work without WiFi or Home Assistant?

Yes. Detection runs on the trap itself. WiFi adds the web page, updates and [Home Assistant](../software/home-assistant.md).

### How accurate is it?

Nobody has measured it yet. Distance and body heat must agree. A hand or a pet in the tube sets it off too.

### Can it send me pictures?

Yes, with the [optional camera](../hardware/camera.md).

### Can I use a different controller or camera?

Only M5Stack's small Atom controllers fit the pins on the socket. The Atom Lite from the socket kit is enough. The [camera](../hardware/camera.md) needs an AtomS3 Lite, which can power it. Larger ones, such as the CoreS3, only fit the socket's Grove port, which has no power readings, so the trap could not notice a stuck relay or an overload.

An Atom with a built-in camera would fit the socket, but there it cannot see into the tube. M5Stack's separate camera is focused at 0.6 m, too far for this tube, so the trap uses one from DFRobot.

### Can I add a battery for power cuts?

It would not catch anything: the vacuum needs the wall outlet too. M5Stack's Atomic Battery Base also cannot take over by itself. It has a switch for either charging or powering, and gives at most 0.3A. Use the [Trap offline](../software/home-assistant.md#trap-offline) alert instead. After a power cut the trap starts again by itself, armed or disarmed as before.

### Which bait works?

Peanut butter is a good start, because a rodent cannot carry it away. Put it in the bait cap.

### How often should I empty it?

Within a day of each catch, before it smells. Then set **Capture Count** back to 0. Home Assistant can [remind you every morning](../software/home-assistant.md#empty-the-canister). The trap cannot smell or see what is in the canister.

### Why did it stop by itself?

Look at the light and read **Last Fault**. Switch off at the cord before you check the tube, the plugs or the vacuum.

- **Blue:** the fault disarmed the trap. Fix the cause, close the trap, turn the power back on and press the button to arm it.
- **Yellow:** the fault is still there. If only a sensor or the power meter does not answer, the trap may still be armed, and the button would then disarm it.
- **Green:** the trap is armed again, so there is nothing to press.

 See [Troubleshooting](troubleshooting.md).

### Can I run several traps?

Yes. Give each one its own `device_name` and `friendly_name` in `esphome/rat-trap.yaml` before you load the firmware. Its entity IDs then start with that name.

## Changing it

### Can I add a sensor?

Yes, any Grove I2C unit with an address other than 0x29, 0x3C or 0x5A. The hub is full, so you need a second Hub Unit. Check the [5V budget](../hardware/electrical.md#5v-budget).

### Can I leave a sensor out?

Yes, but every use of it has to go. For the distance sensor, for example: remove it from `sensors.yaml`, from **Tube Occupied**, **Rodent Detected** and **Run Diagnostics** in `rat-trap-base.yaml`, and from `units_silent` in `safety.yaml`. `esphome config` names many uses you missed. Fewer signals mean more false triggers.

### Can I sell it?

The [license](https://github.com/bandwith/ShopVacRatTrap/blob/main/LICENSE) allows it, but patents may not, and the trap has no safety certification. Talk to a patent attorney first. This is not legal advice.

### Can I use a Raspberry Pi instead?

You can, but it would be a different design, and it would not catch better. This is what changes:

| | Atom Socket (this design) | Raspberry Pi |
|---|---|---|
| Switching the vacuum | Controller, relay, 5V supply and power meter in one unit | The Pi doesn't fit the socket. It needs a separate switched outlet, such as a relay box, and its own 5V supply |
| Fault checks | The meter detects a stuck relay and a vacuum that doesn't start | Lost, unless you add a power meter |
| Power cuts | Restarts quickly | Linux starts more slowly, and a power cut can damage the memory card. A read-only system lowers that risk |
| Software hangs | A watchdog restarts the controller | You have to set up and test a watchdog |
| Firmware | ESPHome | ESPHome doesn't run on it, so the trap logic, sensor driver and simulation must be rewritten. Linux needs updates |
| Printed parts | Ready | New mounts for the Pi and the relay box |
| Cost | See the [Bill of Materials](../hardware/bom.md) | At least $18 more in December 2026, before the memory card and 5V supply |

A Pi is better at handling pictures: it has autofocus cameras and can recognize animals. For that, use one as a separate computer that receives pictures from the [optional camera](../hardware/camera.md). The trap must keep working without it.

A Raspberry Pi Pico W runs ESPHome, but it doesn't fit the socket either.
