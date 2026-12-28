# Project Overview

A rodent walks into the tube toward the bait. When three sensors agree that it is there, the trap switches on a shop vacuum, which pulls it into the canister.

![The assembled trap](../images/assembly.png)

## The parts

| Part | Job |
|------|-----|
| Printed tube | Entrance ramp, front body, bait station, rear body, vacuum adapter |
| Atom Socket | Switched outlet for the vacuum. Its Atom Lite controller runs the firmware, and it also measures power |
| ToF, TMOS PIR and 6-DoF units | Distance, body heat and vibration sensors, snapped onto the front body |
| Hub and one Grove cable | Join the sensors to the controller, through the channel on top of the tube |
| Power cord with switch | The only mains connection, and the emergency stop |

The socket slides into a cradle on the vacuum adapter, so the trap has one cord to the wall. The vacuum plugs into the trap.

## Controls

- **Switch on the power cord**: cuts all power. This is the emergency stop.
- **Button on the Atom Lite**: stops and disarms the trap. Press it again to arm.
- **Light on the Atom Lite**: green = armed, red = vacuum running, blue = disarmed, yellow = fault. The [optional screen](../hardware/screen.md) shows the same and more.
- **Web page or Home Assistant**: settings, history and a manual trigger.

See [Sensor Logic](../hardware/sensor-logic.md) for the detection rule and [Electrical Design](../hardware/electrical.md) for the limits.

## Legal and patent disclaimer

This project is for educational and experimental purposes only. Vacuum-based rodent traps may be covered by patents, and commercial products exist. Before you build, use or distribute this design for anything beyond personal experiments, do your own patent search and talk to a patent attorney.

The authors provide this design "as is", without any warranty, and accept no liability for damages or legal issues.

## Credits

- Original inspiration: <https://shoprodentstoppers.com/products/rat-vac-motion-sensor-rodent-catching-systems>
- Forked from: <https://github.com/shellster/ShopVacRatTrap>
- Vacuum adapter starting point: <https://www.thingiverse.com/thing:1246651>
