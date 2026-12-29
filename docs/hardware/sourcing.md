# Component Sourcing

| Part | Link |
|------|------|
| K055 Atom Socket Kit | [M5Stack](https://shop.m5stack.com/products/atom-socket-kit-hlw8023-jp-us) |
| U010 ToF Unit | [M5Stack](https://shop.m5stack.com/products/tof-sensor-unit) |
| U185 TMOS PIR Unit | [M5Stack](https://shop.m5stack.com/products/tmos-pir-unit-sths34pf80) |
| U119 OLED Unit | [M5Stack](https://shop.m5stack.com/products/oled-unit-1-3-128-64-display) or [DigiKey](https://www.digikey.com/en/products/detail/m5stack-technology-co-ltd/U119/14557726) |
| U006 Hub Unit | [M5Stack](https://shop.m5stack.com/products/mini-hub-module) |
| A034-D Grove Cable, 100cm | [M5Stack](https://shop.m5stack.com/products/4pin-buckled-grove-cable) |
| PWC-105B-06-SW power cord with switch | [Infinite Cables](https://us.infinitecables.com/products/nema-5-15p-to-iec-c13-power-cable-with-on-off-switch-sjt-jacket) |

Quantities and prices are in the [Bill of Materials](bom.md).

## What not to substitute

- **Atom Socket:** order the **JP&US** version. Other versions have different outlets.
- **Power cord:** it must have a switch, because that is the emergency stop. Use 16AWG and a UL-listed cord.
- **ToF Unit:** the VL53L1X version (U172) needs a different driver.

## Possible substitutes

- **OLED Unit:** you can leave it out. The trap works the same, and the light on the controller still shows the status.
- **Grove cable:** any 1m HY2.0-4P cable without a locking tab. Longer cables may cause sensor errors.
- **Power cord:** any UL-listed 16AWG NEMA 5-15P to C13 cord with an inline switch.
