# Screen (optional)

Shows on the trap itself what it is doing. A controller with a built-in screen, the AtomS3R V1B, replaces the Atom Lite on the socket. There is no extra cable, and it plugs in the same way.

!!! warning "Untested"
    The firmware compiles and the pins match M5Stack's drawings, but nobody has run it on this trap yet. Do the [lamp test](../software/testing.md) before you connect a vacuum.

## What it shows

| Top bar | Meaning |
|---------|---------|
| Green, ARMED | Ready |
| Red, VACUUM ON | Vacuum running |
| Blue, DISARMED | Does not fire |
| Yellow, FAULT | The same faults as the [yellow light](../reference/troubleshooting.md#the-light-on-the-atom-lite) |

Below the bar is the number of catches, whether the tube is empty and the measured distance. After a fault, it shows the reason until you arm the trap again.

With the [camera](camera.md), the last picture takes that place, with the number of catches in the corner. The AtomS3R also powers the camera, so the trap keeps a single power cord.

The screen is also the button: press it to stop and disarm the trap, press it again to arm.

## Part

| Qty | Part | Number | Price |
|-----|------|--------|-------|
| 1 | [AtomS3R V1B](https://shop.m5stack.com/products/atoms3r-dev-kit-with-0-85-inch-screen-8mb-psram-v1b) | M5Stack C126-V1B | $16.50 |

[`BOM_SCREEN_OPTION.csv`](https://github.com/bandwith/ShopVacRatTrap/blob/main/BOM_SCREEN_OPTION.csv) is the source for this table. The Atom Lite from the socket kit is then a spare.

Buy the **V1B**. AtomS3R units made before May 2026 have a different screen chip and show a wrong picture with this firmware. The plain AtomS3 does not work.

## Load the firmware

Follow the [Installation Guide](../software/installation.md), but use this file, also for later updates:

```bash
uv run --group firmware esphome run esphome/rat-trap-screen.yaml
```

If the computer does not find the controller, hold the small button on its side for 2 seconds and try again.

In the [assembly](assembly.md#3-socket), push the AtomS3R onto the socket's pins instead of the Atom Lite, and plug the 100cm cable into **its** Grove port.

If the text is turned, change `screen_rotation` in `esphome/packages/atoms3r.yaml`.

!!! note "Changing a trap that already runs"
    Switch the trap off at the cord first. The new controller starts with zero catches and the default settings. Delete the old **Rat Trap** device in Home Assistant before you add the new one, so that the entity names stay the same.

## Show the camera's pictures

This needs the [camera](camera.md) and its automation.

1. In Home Assistant, add the integration **Local file** with the file path `/media/rat_trap/last.jpg`. The file must exist, so take a picture first. Then change the entity ID of the new camera to `camera.trap_last_picture`.
2. Add this at the end of the camera's automation, with the address of your Home Assistant. It must start with `http://`:

```yaml
  - action: esphome.rat_trap_show_picture
    data:
      url: >-
        http://192.168.1.10:8123{{ state_attr('camera.trap_last_picture',
        'entity_picture') }}&width=160&height=120
```

The trap waits until the vacuum is off and the tube is empty before it loads the picture, because loading can hold up the sensors for a few seconds. The picture is gone after a restart, until the next one is taken. Like the original, it is turned by 90 degrees.
