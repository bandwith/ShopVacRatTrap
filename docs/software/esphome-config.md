# ESPHome Configuration

## Files

| File | Contents |
|------|----------|
| `esphome/rat-trap.yaml` | Entry point: name, packages, I2C bus |
| `esphome/rat-trap-camera.yaml` | Firmware of the [optional camera](../hardware/camera.md) |
| `packages/common.yaml` | Board, WiFi, API, updates |
| `packages/sensors.yaml` | Sensors, power meter, detection |
| `packages/safety.yaml` | Arming, overload and stuck-relay checks |
| `packages/rat-trap-base.yaml` | Button, light, relay, trap sequence, settings |
| `packages/detection_logic.h` | The detection rule |
| `components/sths34pf80/` | Driver for the body heat sensor |

Pins are listed in [Electrical Design](../hardware/electrical.md).

## Settings

Change these on the web page or in Home Assistant. They survive a restart.

| Setting | Default | Range |
|---------|---------|-------|
| Detection Near Bound | 10 mm | 10-200 |
| Detection Far Bound | 80 mm | 50-1000 |
| Vibration Threshold | 12 m/s² | 10-30 |
| Vacuum Runtime | 8 s | 1-30 |
| Cooldown Period | 30 s | 10-300 |

`max_power_w` in `safety.yaml` is the socket's limit. Do not raise it.

## I2C addresses

| Unit | Address |
|------|---------|
| ToF (VL53L0X) | 0x29 |
| TMOS PIR (STHS34PF80) | 0x5A |
| 6-DoF (BMI270) | 0x68, set by the switch on the unit |

## Commands

```bash
uv run --group firmware esphome config esphome/rat-trap.yaml   # check
uv run --group firmware esphome run esphome/rat-trap.yaml      # build and load
uv run --group firmware esphome logs esphome/rat-trap.yaml     # watch
```
