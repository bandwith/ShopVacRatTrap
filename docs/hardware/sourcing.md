# Component Sourcing

| Part | Link |
|------|------|
| K055 Atom Socket Kit | [M5Stack](https://shop.m5stack.com/products/atom-socket-kit-hlw8023-jp-us) |
| U010 ToF Unit | [M5Stack](https://shop.m5stack.com/products/tof-sensor-unit) |
| U185 TMOS PIR Unit | [M5Stack](https://shop.m5stack.com/products/tmos-pir-unit-sths34pf80) |
| U228 6-DoF IMU Unit | [M5Stack](https://shop.m5stack.com/products/6-dof-imu-unit-bmi270) |
| U006 Hub Unit | [M5Stack](https://shop.m5stack.com/products/mini-hub-module) |
| A034-D Grove Cable, 100cm | [M5Stack](https://shop.m5stack.com/products/4pin-buckled-grove-cable) |
| PWC-105B-06-SW power cord with switch | [Infinite Cables](https://us.infinitecables.com/products/nema-5-15p-to-iec-c13-power-cable-with-on-off-switch-sjt-jacket) |

Quantities and prices are in the [Bill of Materials](bom.md).

## What not to substitute

- **Atom Socket:** order the **JP&US** version. Other versions have different outlets.
- **Power cord:** it must have a switch, because that is the emergency stop. Use 16AWG and a UL-listed cord.
- **ToF Unit:** the VL53L1X version (U172) needs a different driver.

## Possible substitutes

- **Grove cable:** any 1m HY2.0-4P cable without a locking tab. Longer cables may cause sensor errors.
- **Power cord:** any UL-listed 16AWG NEMA 5-15P to C13 cord with an inline switch.

<a id="automated-bom-management"></a>
## Price checks

The BOM scripts look prices up at Mouser, which does not carry every part here:

```bash
uv run python .github/scripts/bom_manager.py --bom-file BOM_CONSOLIDATED.csv --validate
uv run python .github/scripts/bom_audit.py
```

The first needs a Mouser API key. The second works offline and checks that every sensor in the firmware has a part in the list.
