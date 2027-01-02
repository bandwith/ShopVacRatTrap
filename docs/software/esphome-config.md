---
title: ESPHome Configuration
---

## Files

| File | Contents |
|------|----------|
| `esphome/rat-trap.yaml` | The main file: the name and the packages |
| `esphome/rat-trap-atoms3-lite.yaml` | The same trap with an AtomS3 Lite. Only the board and the pins are different |
| `esphome/rat-trap-camera.yaml` | Firmware of the [optional camera](../hardware/camera.md) |
| `packages/atom-lite.yaml` | Atom Lite: board, pins, status light |
| `packages/display.yaml` | OLED Unit: status and statistics |
| `packages/common.yaml` | WiFi, API, updates, web page |
| `packages/sensors.yaml` | All connected hardware: sensors, power meter, relay, button |
| `packages/safety.yaml` | The arming logic, and the checks for an overload, a stuck relay, and dead sensors |
| `packages/rat-trap-base.yaml` | Detection, trap sequence, settings |
| `components/sths34pf80/` | Driver for the body heat sensor |

The pins are in [Electrical Design](../hardware/electrical.md).

## Settings

You can change these settings on the web page or in Home Assistant. The trap keeps them after a restart.

| Setting | Default | Range |
|---------|---------|-------|
| Detection Far Bound | 50 mm | 30-60 |
| Vacuum Runtime | 8 s | 1-30 |
| Cooldown Period | 30 s | 10-300 |

`max_power_w` in `safety.yaml` is the limit of the socket. Do not increase it.

## I2C addresses

I2C is the two-wire bus that connects the units to the controller.

| Unit | Address |
|------|---------|
| ToF (VL53L0X) | 0x29 |
| TMOS PIR (STHS34PF80) | 0x5A |
| OLED (SH1107) | 0x3C |

## Commands

```bash
uv run --group firmware esphome config esphome/rat-trap.yaml   # check
uv run --group firmware esphome run esphome/rat-trap.yaml      # build and load
uv run --group firmware esphome logs esphome/rat-trap.yaml     # watch
```
