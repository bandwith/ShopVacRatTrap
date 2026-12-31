# Installation Guide

!!! danger "Take the Atom Lite off the socket first"
    Never connect it to a computer while it sits on a socket that is plugged in.

## 1. Install the tools

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) first, then:

```bash
git clone https://github.com/bandwith/ShopVacRatTrap.git
cd ShopVacRatTrap
uv sync --group firmware
```

The ESPHome Device Builder app in Home Assistant works too. Copy the whole `esphome/` folder into it.

## 2. Add your secrets

```bash
cp esphome/secrets.yaml.example esphome/secrets.yaml
```

Fill in `esphome/secrets.yaml` in plain text:

```yaml
wifi_ssid: "YourNetworkName"
wifi_password: "YourPassword"
api_encryption_key: "paste output of: openssl rand -base64 32"
web_password: "YourWebPagePassword"  # user name is "admin"
ap_password: "AtLeast8Characters"
```

Never commit this file.

## 3. Load the firmware

Connect the Atom Lite to your computer with a USB-C data cable:

```bash
uv run --group firmware esphome run esphome/rat-trap.yaml
```

With the [camera option](../hardware/camera.md#load-the-firmware), use `esphome/rat-trap-atoms3-lite.yaml` instead.

After about 10 seconds the light turns yellow, because no sensors are connected yet. Later updates go over WiFi.

## 4. Check the sensors

You can do this before assembly. Plug the 100cm cable, hub and sensors into the Atom Lite while it is on USB power, and restart it. The log should show:

- [ ] WiFi is connected
- [ ] The I2C scan finds `0x29` and `0x5A`

The light is now green.

The power meter only works on the socket.

Next: [Assembly Guide](../hardware/assembly.md), then the [Testing Guide](testing.md).
