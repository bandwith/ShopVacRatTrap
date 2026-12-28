# ShopVac Rat Trap

[![Tests](https://github.com/bandwith/ShopVacRatTrap/actions/workflows/tests.yml/badge.svg)](https://github.com/bandwith/ShopVacRatTrap/actions/workflows/tests.yml)
[![Firmware](https://github.com/bandwith/ShopVacRatTrap/actions/workflows/esphome-compile.yml/badge.svg)](https://github.com/bandwith/ShopVacRatTrap/actions/workflows/esphome-compile.yml)
[![Docs](https://github.com/bandwith/ShopVacRatTrap/actions/workflows/deploy-docs.yml/badge.svg)](https://bandwith.github.io/ShopVacRatTrap/)

A printed tube trap that switches on a shop vacuum when three sensors agree a rodent is inside. It is one unit with one power cord. Every part plugs in or clicks in.

![The assembled trap](docs/images/assembly.png)

- **One vendor, one plug type**: M5Stack parts with Grove cables, about $63
- **No soldering, no mains wiring**: the vacuum plugs into a ready-made switched outlet on the trap
- **Three-signal detection**: distance, body heat and vibration must all agree
- **ESPHome firmware**: works offline, with optional Home Assistant integration
- **Optional camera**: [pictures of what enters the tube](docs/hardware/camera.md), about $21 more
- **Optional screen**: [status, catches and the last picture](docs/hardware/screen.md) on the trap itself, $16.50 more

> [!NOTE]
> The firmware compiles and the 3D models pass their checks, but this design has not been printed or run on hardware yet.

> [!WARNING]
> Only use a 120V vacuum rated 8A or less, and never open the Atom Socket. The switch on the power cord is the emergency stop. Read the [Safety Guidelines](docs/getting-started/safety.md) before you buy anything.

## Build one

1. [Order the parts](docs/hardware/bom.md) and print the files in [`3d_models/`](3d_models/README.md)
2. [Load the firmware](docs/software/installation.md)
3. [Put it together](docs/hardware/assembly.md) with the [wiring diagram](docs/WIRING_DIAGRAM.md)
4. [Test it](docs/software/testing.md), first with a lamp

All documentation is on the [project site](https://bandwith.github.io/ShopVacRatTrap/).

## Contribute

See [Contributing](docs/contributing/index.md). Questions and bugs go to [Issues](https://github.com/bandwith/ShopVacRatTrap/issues).

## License and legal

Licensed under the CERN Open Hardware Licence Version 2 - Permissive (`CERN-OHL-P-2.0`), see [LICENSE](LICENSE).

This project is for educational and experimental purposes. Vacuum-based rodent traps may be covered by patents. Before you build one for anything beyond personal experiments, do your own patent search and talk to a patent attorney. The authors provide this design "as is", without warranty, and accept no liability.

## Credits

- Inspired by the [Rat Vac](https://shoprodentstoppers.com/products/rat-vac-motion-sensor-rodent-catching-systems) from Shop Rodent Stoppers
- Forked from [shellster/ShopVacRatTrap](https://github.com/shellster/ShopVacRatTrap)
