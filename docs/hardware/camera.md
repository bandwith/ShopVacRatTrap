# Camera (optional)

Takes a picture whenever something enters the tube and saves it in Home Assistant. The trap works the same without it. It gets its power from the trap, through the USB-C socket of an AtomS3 Lite, which replaces the Atom Lite on the socket.

!!! warning "Untested"
    The firmware compiles and the printed part passes the model checks, but nobody has printed it or taken a picture with it yet. DFRobot does not say how close the lens can focus. Take a test picture of something 5 cm away before you print the holder.

## Parts

[`BOM_CAMERA_OPTION.csv`](https://github.com/bandwith/ShopVacRatTrap/blob/main/BOM_CAMERA_OPTION.csv) is the source for this table.

| Qty | Part | Number | Price |
|-----|------|--------|-------|
| 1 | [ESP32-S3 AI Camera](https://www.dfrobot.com/product-2899.html), with 160° lens and infrared lights | DFRobot DFR1154 | $18.90 |
| 1 | [AtomS3 Lite](https://www.digikey.com/en/products/detail/m5stack-technology-co-ltd/C124/18070571), the controller that powers it | M5Stack C124 | $7.68 |
| | **Total** | | **$26.58** |

The Atom Lite from the socket kit is then a spare. The camera is also the reason for the other controller: without a camera, keep the Atom Lite.

Also needed: a USB-C to USB-C cable of 50cm or more, and the printed `bait_station_camera` **instead of** `bait_station`. It has the same length and takes the same cap and joint clips.

The speaker and the loose wires from the box are not used.

## Wiring

```mermaid
graph LR
    Atom[AtomS3 Lite on the socket] --> |USB-C cable| Cam[Camera with lights]
```

!!! note "Or use a phone charger"
    To keep the Atom Lite, plug the USB-C cable into a phone charger (5V, 1A or more) instead: a diode in the Atom Lite blocks power out of its USB-C socket. Do the same if the trap restarts when the camera takes a picture: the supply is then [too weak for both](electrical.md#5v-budget). The cord switch does not turn off a camera on a charger.

!!! danger "Never plug the camera into the trap's hub"
    The hub's cables carry 5V, but the camera's white socket is a 3.3V output. Use only its USB-C socket. The Grove port on the socket itself is connected to the relay: leave it empty too.

## Load the firmware

Both use the same `secrets.yaml` as the trap. The first time, load them over USB, before assembly.

**AtomS3 Lite:** follow the [Installation Guide](../software/installation.md), but use this file, also for later updates. If the computer does not find the controller, hold the small button on its side for 2 seconds and try again.

```bash
uv run --group firmware esphome run esphome/rat-trap-atoms3-lite.yaml
```

Then push it onto the socket's pins instead of the Atom Lite, and plug the 100cm cable into **its** Grove port. Wherever a guide says Atom Lite, use this one.

!!! note "Changing a trap that already runs"
    Switch the trap off at the cord first. The new controller starts with zero catches and the default settings. Delete the old **Rat Trap** device in Home Assistant before you add the new one, so that the entity names stay the same.

**Camera:**

1. Plug the camera into your computer with a USB-C data cable.
2. Run `uv run --group firmware esphome run esphome/rat-trap-camera.yaml`.
3. If no port shows up, hold **BOOT** on the camera, press **RST** once and let go of **BOOT**. Then run it again.

Later updates go over WiFi. Home Assistant finds it as **Rat Trap Camera**.

## Assembly

1. Pull the black cap off the lens.
2. Stand `bait_station_camera` on the end with the wide socket.
3. Hold the camera with its lens toward the tube and its USB-C socket up. Put the lower edge behind the lip.
4. Press the upper corners in until both clips snap over the edge.
5. With the power cord unplugged, connect the USB-C cable.

The back of the board stays open. Keep it dry, and clean the tube with a cloth instead of a spray.

## Check the distance sensor

The distance sensor also uses infrared light. With an empty tube, turn on **Light** of the Rat Trap Camera and watch **ToF Distance**. If the value moves by more than a few millimeters, do not use the light while the trap is armed.

## Take pictures

In Home Assistant, create an automation, open the three-dot menu, select **Edit in YAML** and paste this. The first snapshot is thrown away because the camera keeps one old picture waiting.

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

To get the picture on your phone, add this automation too and turn off **Caught a rodent** in the [alerts](../software/home-assistant.md#alerts). Replace `notify.mobile_app_your_phone` with your phone. If the camera is offline, the alert comes without a picture instead of with an old one.

```yaml
alias: Rat Trap - Capture alert with picture
triggers:
  - trigger: state
    entity_id: number.rat_trap_capture_count
    not_from: [unavailable, unknown]
    not_to: [unavailable, unknown]
conditions:
  - condition: template
    value_template: "{{ trigger.to_state.state | int > trigger.from_state.state | int }}"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Rat trap
      message: "Rodent caught at {{ now().strftime('%H:%M') }}"
      data: >-
        {{ dict(tag='rat_trap', image='/media/local/rat_trap/last.jpg')
        if has_value('camera.rat_trap_camera') else dict(tag='rat_trap') }}
```

To see it on the [dashboard](../software/home-assistant.md#dashboard), add the integration **Local file** with the file path `/media/rat_trap/last.jpg`. The file must exist, so take a picture first. Change the entity ID of the new camera to `camera.trap_last_picture`. Then add this below the dashboard's other cards, with the same indentation:

```yaml
  - type: picture-entity
    entity: camera.trap_last_picture
    name: Last picture
    show_state: false
```

The picture is taken about a second after something enters the tube. A rodent that sets the vacuum off sooner may already be gone. The pictures have odd colors or none, because the light is infrared. Rats and mice hardly see it.

## Use it as a Bluetooth sensor

The camera also passes nearby Bluetooth signals to Home Assistant. Home Assistant finds this Bluetooth proxy by itself once the camera is added. It only listens; it cannot connect to Bluetooth devices.

With [Bermuda](https://github.com/agittins/bermuda), a separate integration, it helps to find which room a phone or tag is in:

1. Install Bermuda as its own page describes.
2. Give **Rat Trap Camera** an area under **Settings → Devices & services → ESPHome**. Bermuda reports that area.

One proxy only tells whether something is near the trap. To tell rooms apart, you need proxies in several rooms.

To turn this off, delete `esp32_ble_tracker` and `bluetooth_proxy` from `esphome/rat-trap-camera.yaml`.
