---
title: FAQ
---

## Before you build

### How much does it cost?

The parts cost about $68. You also pay for shipping, filament, and a shop vacuum. The [optional camera](../hardware/camera.md) adds about $27.

### Do I need to solder, code or wire mains?

No. All parts plug in or click in, without bolts. For the firmware, you fill in one file and run one command.

### Is it safe?

You never touch mains wiring, and the switch on the power cord cuts all power. But this is a hobby design without a safety certification, and nobody tried it on hardware yet. Read the [Safety Guidelines](../getting-started/safety.md).

### Which vacuum can I use?

Use a **120V vacuum with 8A or less on the label**. It needs a two-prong plug, a switch that stays on, and a 2.5 inch hose. Many large shop vacuums draw 10-12A. Do not use them. Read [which vacuum you can use](../getting-started/safety.md#vacuum).

### Does it work on 230V?

No. This version of the Atom Socket is for 100-120V.

### Can I use other parts?

Some of them. [Component Sourcing](../hardware/sourcing.md#possible-substitutes) lists the possible substitutes. Mouser, DigiKey, and other shops also sell M5Stack parts.

Never replace the socket with a bare relay. Other sensor boards with the same chips work, but they may not fit the seats.

### Is it humane?

We do not know. The vacuum can hurt or kill the animal. An animal that stays in the canister suffers. Look at the trap often. Read your local rules on trapping, killing, and releasing animals.

## Using it

### Does it work without WiFi or Home Assistant?

Yes. The trap detects rodents by itself. WiFi adds the web page, updates, and [Home Assistant](../software/home-assistant.md).

### How accurate is it?

Nobody measured it yet. Distance and body heat must agree. A hand or a pet in the tube also starts the vacuum.

### Can it send me pictures?

Yes, with the [optional camera](../hardware/camera.md).

### Can I use a different controller or camera?

**Controller:** Only the small Atom controllers from M5Stack fit the pins on the socket. The Atom Lite from the socket kit is enough. The [camera](../hardware/camera.md) needs an AtomS3 Lite, which can power it.

Larger controllers, such as the CoreS3, fit only the Grove port of the socket. That port gives no power readings, so the trap could not detect a stuck relay or an overload.

**Camera:** An Atom with a built-in camera fits the socket, but it cannot see into the tube from there. The separate camera from M5Stack focuses at 0.6 m, which is too far for this tube. For this reason, the trap uses a camera from DFRobot.

### Can I add a battery for power cuts?

A battery does not help, because the vacuum also needs the wall outlet. M5Stack's Atomic Battery Base cannot take over by itself. It has a switch that selects charge or supply, and it gives a maximum of 0.3A.

Use the **Offline** [alert](../software/home-assistant.md#alerts) instead. After a power cut, the trap starts by itself and goes back to its last state, armed or disarmed. If the power cut happened during a run, the trap is disarmed.

### Which bait works?

Start with peanut butter, because a rodent cannot carry it away. Put the bait into the bait cap.

### How often should I empty it?

Empty the canister within one day after each capture, before it smells. Then set **Capture Count** to 0. Home Assistant can [remind you every morning](../software/home-assistant.md#alerts). The trap cannot detect what is in the canister.

### Why did it stop by itself?

Look at the light and read **Last Fault**. Turn off the cord switch and unplug the trap before you touch the tube, the plugs, or the vacuum.

- **Blue:** The fault disarmed the trap. Correct the cause and close the trap. Plug in the trap and turn on the cord switch. Then press the button on the Atom Lite to arm the trap.
- **Yellow:** The fault is still there. If only a sensor or the power meter does not answer, the trap may still be armed. In that case, the button disarms the trap.
- **Green:** The trap is armed again. You do not need to press the button.

[Troubleshooting](troubleshooting.md) explains each fault.

### Can I run several traps?

Yes. Give each trap its own `device_name` and `friendly_name` in `esphome/rat-trap.yaml` before you load the firmware. The entity IDs of the trap then start with that name.

## Changing it

### Can I add a sensor?

Yes. You can add any Grove I2C unit that does not use address 0x29, 0x3C, or 0x5A. The hub is full, so you need a second Hub Unit. Read the [5V budget](../hardware/electrical.md#5v-budget) first.

### Can I leave a sensor out?

Yes, but you must remove every use of that sensor. With fewer signals, the trap starts the vacuum by mistake more often.

For example, remove the distance sensor from these places:

- `sensors.yaml`
- **Tube Occupied**, **Rodent Detected**, and **Run Diagnostics** in `rat-trap-base.yaml`
- `units_silent` in `safety.yaml`

`esphome config` names many of the uses that you missed, but not all of them.

### Can I sell it?

The [license](https://github.com/bandwith/ShopVacRatTrap/blob/main/LICENSE) allows it, but patents may not. The trap also has no safety certification. Talk to a patent attorney first. This answer is not legal advice.

### Can I use a Raspberry Pi instead?

You can, but it is a different design, and it does not catch better. The table shows what changes:

| Topic | Atom Socket (this design) | Raspberry Pi |
|---|---|---|
| Vacuum control | The controller, relay, 5V supply, and power meter are one unit | The Pi does not fit the socket. It needs a separate switched outlet, such as a relay box, and its own 5V supply |
| Fault checks | The meter detects a stuck relay and a vacuum that does not start | You lose these checks, unless you add a power meter |
| Power cuts | The controller restarts quickly | Linux starts more slowly, and a power cut can damage the memory card. A read-only system decreases that risk |
| Software crashes | A watchdog restarts the controller | You must set up and test a watchdog |
| Firmware | ESPHome | ESPHome does not run on a Pi. You must write the trap logic, the sensor driver, and the simulation again. Linux needs updates |
| Printed parts | Ready | You need new mounts for the Pi and the relay box |
| Cost | See the [Bill of Materials](../hardware/bom.md) | At least $18 more in December 2026, before the memory card and the 5V supply |

A Pi is better for pictures. It has autofocus cameras and can recognize animals. For that purpose, use the Pi as a separate computer that receives pictures from the [optional camera](../hardware/camera.md). The trap must continue to work without it.

A Raspberry Pi Pico W runs ESPHome, but it does not fit the socket either.
