# ShopVac Rat Trap

> **⚠️ Work in Progress ⚠️**
>
> This project is under active development. Documentation, features, and hardware recommendations are subject to change.

## 🎯 Overview

A printed tube trap that switches on a shop vacuum when three sensors agree a rodent is inside. It is one unit with one power cord. Every part plugs in or clicks in.

![The assembled trap](docs/images/assembly.png)

- **One vendor, one plug type**: M5Stack parts with Grove cables, about $63
- **No soldering, no mains wiring**: the vacuum plugs into a ready-made switched outlet on the trap
- **Three-signal detection**: distance, body heat and vibration must all agree
- **ESPHome firmware**: works offline, with optional Home Assistant integration
- **Optional camera**: [pictures of what enters the tube](docs/hardware/camera.md), about $25 more

**Status:** the firmware compiles and the 3D models pass their checks, but this design has not been printed or run on hardware yet.

## 🔐 Safety

**⚠️ Only use a 120V vacuum rated 8A or less. Never open the Atom Socket.** The switch on the power cord is the emergency stop.

**Read the [Safety Guidelines](docs/getting-started/safety.md) before you buy anything.**

## 🚀 Quick Start

1. [Order the parts](docs/hardware/bom.md) and print the files in [`3d_models/`](3d_models/README.md)
2. [Load the firmware](docs/software/installation.md)
3. [Put it together](docs/hardware/assembly.md) with the [wiring diagram](docs/WIRING_DIAGRAM.md)
4. [Test it](docs/software/testing.md), first with a lamp

Preview the documentation with `uv sync --group docs && uv run mkdocs serve`.

## 📖 Documentation Structure

| Document | Purpose |
|----------|---------|
| [Getting Started](docs/getting-started/index.md) | Safety, overview, quick start |
| [Hardware](docs/hardware/index.md) | Parts, electrical, assembly, sensor logic |
| [Software](docs/software/index.md) | ESPHome, testing, Home Assistant |
| [Reference](docs/reference/index.md) | Troubleshooting, FAQ, glossary |
| [Contributing](docs/contributing/index.md) | How to contribute, code style |

## 🤝 Contributing

Contributions welcome! See [Contributing Guide](docs/contributing/development.md) for guidelines.

**Quick setup:**
```bash
# Install dependencies (add --group firmware for the ESPHome toolchain)
uv sync
source .venv/bin/activate

# Install prek hooks
prek install
```

**Code style:** [Contributing Guide](docs/contributing/code-style.md)

## 📜 License

Licensed under the CERN Open Hardware Licence Version 2 - Permissive (`CERN-OHL-P-2.0`) - see [LICENSE](LICENSE) file.

## ⚠️ Legal Disclaimer

**IMPORTANT:** This project is for educational and experimental purposes only.

The vacuum-based rodent trap concept may be subject to patent protection. Before building, especially for commercial purposes:

1. Conduct thorough patent research
2. Consult with a patent attorney

The authors provide this design "as is" without warranty and assume no liability for legal issues arising from its use.

## 🙏 Credits

- **Inspiration**: [Shop Rodent Stoppers Rat Vac](https://shoprodentstoppers.com/products/rat-vac-motion-sensor-rodent-catching-systems)
- **Forked From**: [shellster/ShopVacRatTrap](https://github.com/shellster/ShopVacRatTrap)

## 📞 Support

- **Documentation**: [Read the Docs](https://shopvac-rat-trap.readthedocs.io)
- **Issues**: [GitHub Issues](https://github.com/bandwith/ShopVacRatTrap/issues)
- **Discussions**: [GitHub Discussions](https://github.com/bandwith/ShopVacRatTrap/discussions)
- **Community**: [Home Assistant](https://community.home-assistant.io) | [ESPHome Discord](https://discord.gg/KhAMKrd)

---

**Ready to build?** → [Quick Start Guide](docs/getting-started/quick-start.md)
