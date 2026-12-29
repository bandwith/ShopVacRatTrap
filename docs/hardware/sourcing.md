# Component Sourcing

| Part | M5Stack | Mouser | DigiKey |
|------|---------|--------|---------|
| K055 Atom Socket Kit | [shop](https://shop.m5stack.com/products/atom-socket-kit-hlw8023-jp-us) | [170-K055](https://www.mouser.com/ProductDetail/170-K055) | [K055](https://www.digikey.com/en/products/detail/m5stack-technology-co-ltd/K055/21357391) |
| U010 ToF Unit | [shop](https://shop.m5stack.com/products/tof-sensor-unit) | [170-U010](https://www.mouser.com/ProductDetail/170-U010) | [search](https://www.digikey.com/en/products/result?keywords=M5Stack%20U010) |
| U185 TMOS PIR Unit | [shop](https://shop.m5stack.com/products/tmos-pir-unit-sths34pf80) | [170-U185](https://www.mouser.com/ProductDetail/170-U185) | [search](https://www.digikey.com/en/products/result?keywords=M5Stack%20U185) |
| U119 OLED Unit | [shop](https://shop.m5stack.com/products/oled-unit-1-3-128-64-display) | [170-U119](https://www.mouser.com/ProductDetail/170-U119) | [U119](https://www.digikey.com/en/products/detail/m5stack-technology-co-ltd/U119/14557726) |
| U006 Hub Unit | [shop](https://shop.m5stack.com/products/mini-hub-module) | [170-U006](https://www.mouser.com/ProductDetail/170-U006) | [search](https://www.digikey.com/en/products/result?keywords=M5Stack%20U006) |
| A034-D Grove Cable, 100cm | [shop](https://shop.m5stack.com/products/4pin-buckled-grove-cable) | [170-A034-D](https://www.mouser.com/ProductDetail/170-A034-D) | [search](https://www.digikey.com/en/products/result?keywords=M5Stack%20A034-D) |
| C124 AtomS3 Lite, only for the [camera](camera.md) | [shop](https://shop.m5stack.com/products/atoms3-lite-esp32s3-dev-kit) | [170-C124](https://www.mouser.com/ProductDetail/170-C124) | [C124](https://www.digikey.com/en/products/detail/m5stack-technology-co-ltd/C124/18070571) |

These come from other shops:

| Part | Link |
|------|------|
| PWC-105B-06-SW power cord with switch | [Infinite Cables](https://us.infinitecables.com/products/nema-5-15p-to-iec-c13-power-cable-with-on-off-switch-sjt-jacket) |
| DFR1154 camera, optional | [DFRobot](https://www.dfrobot.com/product-2899.html) or [DigiKey](https://www.digikey.com/en/products/detail/dfrobot/DFR1154/27526978) |

Check the stock before you order: a part can be sold out at one shop and in stock at the next. In the USA, Mouser adds a tariff to most of these parts, about 30 to 38% in December 2026.

Quantities and prices are in the [Bill of Materials](bom.md).

## What not to substitute

- **Atom Socket:** order the **JP&US** version. Other versions have different outlets.
- **Power cord:** it must have a switch, because that is the emergency stop. Use 16AWG and a UL-listed cord.
- **ToF Unit:** the VL53L1X version (U172) needs a different driver.

## Possible substitutes

- **OLED Unit:** you can leave it out. The trap works the same, and the light on the controller still shows the status.
- **Grove cable:** any 1m HY2.0-4P cable without a locking tab. Longer cables may cause sensor errors.
- **Power cord:** any UL-listed 16AWG NEMA 5-15P to C13 cord with an inline switch.
