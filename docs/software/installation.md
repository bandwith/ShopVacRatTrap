---
title: Installation Guide
---

:::danger[Take the Atom Lite off the socket first]
Never connect the Atom Lite to a computer while it is on a socket that has power.
:::

## 1. Install the tools

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/).
2. Run these commands:

```bash
git clone https://github.com/bandwith/ShopVacRatTrap.git
cd ShopVacRatTrap
uv sync --group firmware
```

You can also use the ESPHome Device Builder app in Home Assistant. In that case, copy the whole `esphome/` folder into the app.

:::note[Intel Mac]
`uv sync` does not work on a Mac with an Intel processor. On an Intel Mac, use the ESPHome Device Builder app.
:::

## 2. Add your secrets

Copy the example file:

```bash
cp esphome/secrets.yaml.example esphome/secrets.yaml
```

Open `esphome/secrets.yaml` and enter your own values as plain text:

```yaml
wifi_ssid: "YourNetworkName"
wifi_password: "YourPassword"
api_encryption_key: "paste output of: openssl rand -base64 32"
web_password: "YourWebPagePassword"  # for the controls; user name is "admin"
ap_password: "AtLeast8Characters"
```

Never commit this file.

## 3. Load the firmware

1. Connect the Atom Lite to your computer with a USB-C data cable.
2. Run this command. For the [camera option](../hardware/camera.md#load-the-firmware), use `esphome/rat-trap-atoms3-lite.yaml` instead:

```bash
uv run --group firmware esphome run esphome/rat-trap.yaml
```

After about 10 seconds, the light turns yellow, because no sensors are connected yet. Later updates use WiFi.

## 4. Check the sensors

You can do this step before you assemble the trap.

1. Unplug the USB cable.
2. Connect the 100cm cable, the hub, and the sensors to the Atom Lite.
3. Plug in the USB cable.
4. Run this command. It restarts the controller and shows the start-up log. With an AtomS3 Lite, use its file name instead:

```bash
uv run --group firmware esphome logs --reset esphome/rat-trap.yaml
```

Then check these results in the log and on the Atom Lite:

- [ ] The log shows a WiFi connection
- [ ] The I2C scan finds `0x29` and `0x5A`
- [ ] The light is green

The power meter works only when the Atom Lite is on the socket.

Next, follow the [Assembly Guide](../hardware/assembly.md). Then follow the [Testing Guide](testing.md).
