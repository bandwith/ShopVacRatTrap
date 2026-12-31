# ShopVac Rat Trap

[![Tests](https://github.com/bandwith/ShopVacRatTrap/actions/workflows/tests.yml/badge.svg)](https://github.com/bandwith/ShopVacRatTrap/actions/workflows/tests.yml)
[![Firmware](https://github.com/bandwith/ShopVacRatTrap/actions/workflows/esphome-compile.yml/badge.svg)](https://github.com/bandwith/ShopVacRatTrap/actions/workflows/esphome-compile.yml)
[![Docs](https://github.com/bandwith/ShopVacRatTrap/actions/workflows/deploy-docs.yml/badge.svg)](https://bandwith.github.io/ShopVacRatTrap/)

This trap is a printed tube with two sensors and a shop vacuum. When both sensors detect a rodent, the trap starts the vacuum. The trap is one unit with one power cord. All parts plug in or click in.

![The assembled trap lies on the floor. From left to right: the entrance tube, the front body with the display and a sensor, the bait station, and the hose adapter with the Atom Socket in its cradle. Red clips hold the sections together.](docs/images/assembly.png)

- **One vendor, one plug type**: M5Stack parts with Grove cables, about $68
- **No soldering, no mains wiring**: the vacuum plugs into a finished, switched outlet on the trap
- **Two signals**: distance and body heat must agree
- **Display on the trap**: shows the status, your next step, and the number of captures, without a phone
- **ESPHome firmware**: works offline, and can connect to Home Assistant
- **One build with [options](docs/getting-started/options.md)**: pipe entrance, camera, phone alerts, and dashboard, in any combination

> [!NOTE]
> The firmware compiles, and the 3D models pass their checks. Nobody printed or ran this design on hardware yet.

> [!WARNING]
> Use only a 120V vacuum with 8A or less on the label. Never open the Atom Socket. The switch on the power cord is the emergency stop. Read the [Safety Guidelines](docs/getting-started/safety.md) before you buy anything.

## Build one

1. [Choose your options](docs/getting-started/options.md).
2. [Order the parts](docs/hardware/bom.md).
3. Print the files in [`3d_models/`](3d_models/README.md).
4. [Load the firmware](docs/software/installation.md).
5. [Assemble the trap](docs/hardware/assembly.md). Use the [wiring diagram](docs/WIRING_DIAGRAM.md).
6. [Test the trap](docs/software/testing.md), first with a lamp.

The [project site](https://bandwith.github.io/ShopVacRatTrap/) has all the guides.

## Contribute

Read [Contributing](docs/contributing/index.md). Put questions and bugs in [Issues](https://github.com/bandwith/ShopVacRatTrap/issues).

## License and legal

Licensed under the CERN Open Hardware Licence Version 2 - Permissive (`CERN-OHL-P-2.0`), see [LICENSE](LICENSE).

This project is for educational and experimental purposes. Vacuum-based rodent traps may be covered by patents. Before you build one for anything beyond personal experiments, do your own patent search and talk to a patent attorney. The authors provide this design "as is", without warranty, and accept no liability.

## Credits

- Inspired by the [Rat Vac](https://shoprodentstoppers.com/products/rat-vac-motion-sensor-rodent-catching-systems) from Shop Rodent Stoppers
- Forked from [shellster/ShopVacRatTrap](https://github.com/shellster/ShopVacRatTrap)
