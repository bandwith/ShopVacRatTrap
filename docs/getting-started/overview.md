---
title: Project Overview
---

A rodent walks into the tube toward the bait. When two sensors detect it at the same time, the trap starts a shop vacuum. The vacuum pulls the rodent into its canister.

![The assembled trap lies on the floor. From left to right: the entrance tube, the front body with the display and a sensor, the bait station, and the hose adapter with the Atom Socket in its cradle. Red clips hold the sections together.](../images/assembly.png)

## The parts

| Part | Job |
|------|-----|
| Printed tube | Holds everything. It has an entrance ramp, a front body, a bait station, and a vacuum adapter |
| Atom Socket | Is the switched outlet for the vacuum, and measures its power. The Atom Lite controller on the socket runs the firmware |
| ToF and TMOS PIR units | Measure distance and body heat. They snap onto the front body |
| OLED unit | Is the display. It sits on the front body and tilts up, so that you can read it from above |
| Hub and one Grove cable | Connect the sensors and the display to the controller. The cable runs through the channel on top of the tube |
| Power cord with switch | Is the only mains connection, and the emergency stop |

The socket slides into a cradle on the vacuum adapter. The vacuum plugs into the socket. The trap has one cord to the wall outlet.

## Controls

- **Cord switch**: cuts all power. This is the emergency stop.
- **Button on the Atom Lite**: stops the vacuum and disarms the trap. Press the button again to arm the trap.
- **Light on the Atom Lite**: green = armed, red = vacuum on, blue = disarmed, yellow = fault.
- **Display**: shows the status and your next step. Every few seconds it shows the total captures, the visits, and the time of the last capture. The display works without Home Assistant. It cannot arm or stop the trap.
- **Web page or Home Assistant**: shows the settings and a manual trigger. Home Assistant also shows the history. The [dashboard](../software/home-assistant.md#dashboard) shows the same information as the display on a phone or tablet.

[Sensor Logic](../hardware/sensor-logic.md) explains the detection rule. [Electrical Design](../hardware/electrical.md) lists the limits.

## Legal and patent disclaimer

This project is for educational and experimental purposes only. Vacuum-based rodent traps may be covered by patents, and commercial products exist. Before you build, use or distribute this design for anything beyond personal experiments, do your own patent search and talk to a patent attorney.

The authors provide this design "as is", without any warranty, and accept no liability for damages or legal issues.

## Credits

- Original inspiration: <https://shoprodentstoppers.com/products/rat-vac-motion-sensor-rodent-catching-systems>
- Forked from: <https://github.com/shellster/ShopVacRatTrap>
- Vacuum adapter starting point: <https://www.thingiverse.com/thing:1246651>
