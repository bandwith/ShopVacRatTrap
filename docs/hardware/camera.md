# Camera (optional)

Takes a picture whenever something enters the tube and saves it in Home Assistant. The trap works the same without it. It gets its power from the trap, through the USB-C socket of the [AtomS3R with a screen](screen.md).

!!! warning "Untested"
    The firmware compiles and the printed part passes the model checks, but nobody has printed it or taken a picture with it yet. The lens is focused at 0.6 m and the rodent is about 5 cm away, so expect a soft picture: enough to see what is there, not fine detail.

## Parts

[`BOM_CAMERA_OPTION.csv`](https://github.com/bandwith/ShopVacRatTrap/blob/main/BOM_CAMERA_OPTION.csv) is the source for this table.

| Qty | Part | Number | Price |
|-----|------|--------|-------|
| 1 | [Unit CamS3-5MP](https://shop.m5stack.com/products/unit-cams3-wi-fi-camera-5mp), with USB-C adapter | M5Stack U174-B | $17.50 |
| 1 | [RGB Unit](https://shop.m5stack.com/products/rgb-unit), the light | M5Stack U003 | $3.95 |
| | **Total** | | **$21.45** |

Also needed: the [AtomS3R](screen.md) on the socket, a USB-C to USB-C cable of 50cm or more, a **USB-C data blocker**, and the printed `bait_station_camera` **instead of** `bait_station`. It takes the same cap and bolts and makes the trap 45mm longer.

## Wiring

```mermaid
graph LR
    Atom[AtomS3R on the socket<br/>USB-C socket] --> |data blocker and<br/>USB-C cable| Adapter[USB-C adapter<br/>from the camera box]
    Adapter --> |20cm, into socket OUT| Light[RGB Unit<br/>light]
    Light --> |20cm, from socket IN| Cam[Unit CamS3-5MP<br/>camera]
```

The light passes the 5V on to the camera. The camera controls the light through the same cable, on GPIO20. If you swap **IN** and **OUT**, the camera works but the light stays dark.

!!! danger "Use the data blocker"
    A USB-C cable also has data wires. Without the blocker they connect the light's 5V data output to a 3.3V pin of the AtomS3R, which can damage it. To check yours, take the AtomS3R off the socket and put the blocker between it and a computer. The AtomS3R must start, but the computer must not find a serial port.

!!! note "With the Atom Lite, use a phone charger"
    A diode in the Atom Lite blocks power out of its USB-C socket. Plug the USB-C cable into a phone charger (5V, 1A or more) instead. Do the same if the trap restarts when the camera takes a picture: the supply is then [too weak for both](electrical.md#5v-budget). The cord switch does not turn off a camera on a charger.

!!! danger "Never plug the camera into the trap's hub"
    Its two signal wires are USB lines. They would block the sensors. The Grove port on the socket itself is connected to the relay: leave it empty too.

## Load the firmware

It uses the same `secrets.yaml` as the trap. The first time, load it over USB, before assembly and without the light:

1. Bridge **G0** and **G** on the back of the camera with a jumper wire from its box.
2. Plug the camera into the USB-C adapter and the adapter into your computer.
3. Run `uv run --group firmware esphome run esphome/rat-trap-camera.yaml`.
4. Unplug it and remove the jumper wire.

Later updates go over WiFi. Home Assistant finds it as **Rat Trap Camera**.

## Assembly

Stand `bait_station_camera` on the end with the wide socket. All units click in like the [sensors](assembly.md#1-sensors).

| Position | Unit | Direction |
|----------|------|-----------|
| Side with the large window, upper | Camera | Lens toward the tube, cable up |
| Side with the large window, lower | RGB Unit | LEDs toward the tube, socket **IN** up |

Connect the cables as shown above, with the power cord unplugged.

## Take pictures

Add this [automation](../software/home-assistant.md#automations) to Home Assistant. The first snapshot is thrown away because the camera keeps one old picture waiting.

```yaml
alias: Rat Trap - Take picture
triggers:
  - trigger: state
    entity_id: binary_sensor.rat_trap_tube_occupied
    from: "off"
    to: "on"
actions:
  - action: light.turn_on
    target:
      entity_id: light.rat_trap_camera_light
    data:
      rgb_color: [255, 255, 255]
      brightness_pct: 50
  - delay:
      milliseconds: 500
  - action: camera.snapshot
    continue_on_error: true
    target:
      entity_id: camera.rat_trap_camera
    data:
      filename: /media/rat_trap/last.jpg
  - action: camera.snapshot
    continue_on_error: true
    target:
      entity_id: camera.rat_trap_camera
    data:
      filename: /media/rat_trap/last.jpg
  - action: camera.snapshot
    continue_on_error: true
    target:
      entity_id: camera.rat_trap_camera
    data:
      filename: "/media/rat_trap/{{ now().strftime('%Y-%m-%d_%H-%M-%S') }}.jpg"
  - action: light.turn_off
    target:
      entity_id: light.rat_trap_camera_light
```

The pictures appear under **Media → My media → rat_trap**. They are turned by 90 degrees, because the camera sits along the tube. Nothing deletes old ones.

To get the picture with the [capture alert](../software/home-assistant.md#capture-alert), add this line under its inner `data:`, next to `tag:`:

```yaml
        image: /media/local/rat_trap/last.jpg
```

To see it on the trap itself, add the [optional screen](screen.md).

The picture is taken about a second after something enters the tube. A rodent that sets the vacuum off sooner may already be gone. The light may also startle it.

## Use it as a Bluetooth sensor

The camera also passes nearby Bluetooth signals to Home Assistant. Home Assistant finds this Bluetooth proxy by itself once the camera is added. It only listens; it cannot connect to Bluetooth devices.

With [Bermuda](https://github.com/agittins/bermuda), a separate integration, it helps to find which room a phone or tag is in:

1. Install Bermuda as its own page describes.
2. Give **Rat Trap Camera** an area under **Settings → Devices & services → ESPHome**. Bermuda reports that area.

One proxy only tells whether something is near the trap. To tell rooms apart, you need proxies in several rooms.

To turn this off, delete `esp32_ble_tracker` and `bluetooth_proxy` from `esphome/rat-trap-camera.yaml`.
