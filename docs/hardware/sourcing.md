---
title: Component Sourcing
---

| Part | M5Stack | Mouser | DigiKey |
|------|---------|--------|---------|
| K055 Atom Socket Kit | [K055 at M5Stack](https://shop.m5stack.com/products/atom-socket-kit-hlw8023-jp-us) | [170-K055](https://www.mouser.com/ProductDetail/170-K055) | [K055](https://www.digikey.com/en/products/detail/m5stack-technology-co-ltd/K055/21357391) |
| U010 ToF Unit | [U010 at M5Stack](https://shop.m5stack.com/products/tof-sensor-unit) | [170-U010](https://www.mouser.com/ProductDetail/170-U010) | [search for U010](https://www.digikey.com/en/products/result?keywords=M5Stack%20U010) |
| U185 TMOS PIR Unit | [U185 at M5Stack](https://shop.m5stack.com/products/tmos-pir-unit-sths34pf80) | [170-U185](https://www.mouser.com/ProductDetail/170-U185) | [search for U185](https://www.digikey.com/en/products/result?keywords=M5Stack%20U185) |
| U119 OLED Unit | [U119 at M5Stack](https://shop.m5stack.com/products/oled-unit-1-3-128-64-display) | [170-U119](https://www.mouser.com/ProductDetail/170-U119) | [U119](https://www.digikey.com/en/products/detail/m5stack-technology-co-ltd/U119/14557726) |
| U006 Hub Unit | [U006 at M5Stack](https://shop.m5stack.com/products/mini-hub-module) | [170-U006](https://www.mouser.com/ProductDetail/170-U006) | [search for U006](https://www.digikey.com/en/products/result?keywords=M5Stack%20U006) |
| A034-D Grove Cable, 100cm | [A034-D at M5Stack](https://shop.m5stack.com/products/4pin-buckled-grove-cable) | [170-A034-D](https://www.mouser.com/ProductDetail/170-A034-D) | [search for A034-D](https://www.digikey.com/en/products/result?keywords=M5Stack%20A034-D) |
| C124 AtomS3 Lite, only for the [camera](camera.md) | [C124 at M5Stack](https://shop.m5stack.com/products/atoms3-lite-esp32s3-dev-kit) | [170-C124](https://www.mouser.com/ProductDetail/170-C124) | [C124](https://www.digikey.com/en/products/detail/m5stack-technology-co-ltd/C124/18070571) |

These parts come from other shops:

| Part | Link |
|------|------|
| PWC-105B-06-SW power cord with switch | [Infinite Cables](https://us.infinitecables.com/products/nema-5-15p-to-iec-c13-power-cable-with-on-off-switch-sjt-jacket) |
| DFR1154 camera, optional | [DFRobot](https://www.dfrobot.com/product-2899.html) or [DigiKey](https://www.digikey.com/en/products/detail/dfrobot/DFR1154/27526978) |

Look at the stock before you order. One shop can sell out while another shop still has the part. In the USA, Mouser adds a tariff to most of these parts. The tariff was about 30 to 38% in December 2026.

The quantities and prices are in the [Bill of Materials](bom.md).

## What not to substitute

- **Atom Socket:** Order the **JP&US** version. Other versions have different outlets.
- **Power cord:** The cord must have a switch, because the switch is the emergency stop. The cord must be 16AWG and UL-listed.
- **ToF Unit:** Do not order the VL53L1X version (U172). It needs a different driver.

## Possible substitutes

- **OLED Unit:** You can leave it out. The trap works the same, and the light on the controller still shows the status.
- **Grove cable:** You can use any 1m HY2.0-4P cable without a locking tab. A longer cable can cause sensor errors.
- **Power cord:** You can use any UL-listed 16AWG NEMA 5-15P to C13 cord with a switch in the cord.
