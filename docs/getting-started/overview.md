# Project Overview

A rodent walks into the tube toward the bait. When two sensors agree that it is there, the trap switches on a shop vacuum, which pulls it into the canister.

![The assembled trap](../images/assembly.png)

## The parts

| Part | Job |
|------|-----|
| Printed tube | Entrance ramp, front body, bait station, vacuum adapter |
| Atom Socket | Switched outlet for the vacuum. Its Atom Lite controller runs the firmware, and it also measures power |
| ToF and TMOS PIR units | Distance and body heat sensors, snapped onto the front body |
| OLED unit | Display on the same printed section, tilted up so that you can read it from above |
| Hub and one Grove cable | Join the sensors and the display to the controller, through the channel on top of the tube |
| Power cord with switch | The only mains connection, and the emergency stop |

The socket slides into a cradle on the vacuum adapter, so the trap has one cord to the wall. The vacuum plugs into the trap.

## Controls

- **Switch on the power cord**: cuts all power. This is the emergency stop.
- **Button on the Atom Lite**: stops and disarms the trap. Press it again to arm.
- **Light on the Atom Lite**: green = armed, red = vacuum running, blue = disarmed, yellow = fault.
- **Display**: status and what to do next, and every few seconds the statistics: all catches, visits and the last catch. It works without Home Assistant and cannot arm or stop anything.
- **Web page or Home Assistant**: settings, history and a manual trigger. The [dashboard](../software/home-assistant.md#dashboard) shows the same on a phone or tablet.

See [Sensor Logic](../hardware/sensor-logic.md) for the detection rule and [Electrical Design](../hardware/electrical.md) for the limits.

## Legal and patent disclaimer

This project is for educational and experimental purposes only. Vacuum-based rodent traps may be covered by patents, and commercial products exist. Before you build, use or distribute this design for anything beyond personal experiments, do your own patent search and talk to a patent attorney.

The authors provide this design "as is", without any warranty, and accept no liability for damages or legal issues.

## Credits

- Original inspiration: <https://shoprodentstoppers.com/products/rat-vac-motion-sensor-rodent-catching-systems>
- Forked from: <https://github.com/shellster/ShopVacRatTrap>
- Vacuum adapter starting point: <https://www.thingiverse.com/thing:1246651>
