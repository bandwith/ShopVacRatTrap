---
title: Camera (optional)
---

The camera takes a picture when something enters the tube. Home Assistant saves the picture. The trap works the same without the camera.

The camera gets its power from the trap, through the USB-C socket of an AtomS3 Lite. This controller replaces the Atom Lite on the socket.

:::caution[Nobody tested the camera yet]
The firmware compiles, and the printed part passes the model checks. Nobody printed the part or took a picture with it. DFRobot does not say how close the lens can focus. Before you print the holder, take a test picture of an object 5 cm away.
:::

## Parts

This table comes from [`BOM_CAMERA_OPTION.csv`](https://github.com/bandwith/ShopVacRatTrap/blob/main/BOM_CAMERA_OPTION.csv).

| Qty | Part | Number | Price |
|-----|------|--------|-------|
| 1 | [ESP32-S3 AI Camera](https://www.dfrobot.com/product-2899.html), with 160° lens and infrared lights | DFRobot DFR1154 | $18.90 |
| 1 | [AtomS3 Lite](https://www.digikey.com/en/products/detail/m5stack-technology-co-ltd/C124/18070571), the controller that powers it | M5Stack C124 | $7.68 |
| | **Total** | | **$26.58** |

You also need these items:

- A USB-C to USB-C cable of 50cm or more
- The printed part `bait_station_camera` **instead of** `bait_station`. It has the same length and uses the same cap and joint clips

Only the camera needs the AtomS3 Lite. Without a camera, keep the Atom Lite. With a camera, the Atom Lite from the socket kit is a spare.

You do not need the speaker and the loose wires from the camera box.

## Wiring

Connect the AtomS3 Lite on the socket to the camera with the USB-C cable. This is the only cable of the camera.

:::danger[Never plug the camera into the hub of the trap]
The cables of the hub carry 5V, but the white socket of the camera is a 3.3V output. Use only the USB-C socket of the camera. Leave the Grove port on the Atom Socket empty too, because it connects to the relay.
:::

:::note[You can use a phone charger instead]
To keep the Atom Lite, plug the USB-C cable of the camera into a phone charger (5V, 1A or more). You need the charger because a diode in the Atom Lite blocks power out of its USB-C socket.

Also use a charger if the trap restarts when the camera takes a picture. In that case, the supply of the socket is [too weak for both](electrical.md#5v-budget).

The cord switch does not turn off a camera on a charger.
:::

## Load the firmware

Both devices use the same `secrets.yaml` as the trap. Load the firmware over USB the first time, before you assemble the parts.

### AtomS3 Lite

1. Follow the [Installation Guide](../software/installation.md), but use the command below. Use this file for later updates too.
2. If the computer does not find the controller, hold the small button on its side for 2 seconds. Then try again.
3. Push the AtomS3 Lite onto the pins of the socket, in place of the Atom Lite.
4. Plug the 100cm cable into the Grove port **on the AtomS3 Lite**.

```bash
uv run --group firmware esphome run esphome/rat-trap-atoms3-lite.yaml
```

When a guide says Atom Lite, use the AtomS3 Lite.

:::note[If your trap already works with an Atom Lite]
Turn off the cord switch and unplug the trap first. The new controller starts with zero captures and the default settings. In Home Assistant, delete the old **Rat Trap** device before you add the new one. Then the entity names stay the same.
:::

### Camera

1. Plug the camera into your computer with a USB-C data cable.
2. Run `uv run --group firmware esphome run esphome/rat-trap-camera.yaml`.
3. If the command shows no port, hold **BOOT** on the camera, press **RST** once, and release **BOOT**. Then run the command again.

Later updates use WiFi. Home Assistant finds the camera as **Rat Trap Camera**.

## Assembly

1. Turn off the cord switch and unplug the trap.
2. Pull the black cap off the lens.
3. Put `bait_station_camera` on the end with the wide socket.
4. Hold the camera with its lens toward the tube and its USB-C socket up.
5. Put the lower edge of the camera behind the lip.
6. Push the upper corners in until both clips snap over the edge.
7. Connect the USB-C cable.

The back of the board has no cover. Keep it dry. Clean the tube with a cloth, not with a spray.

## Check the distance sensor

The distance sensor also uses infrared light, so the light of the camera can disturb it.

1. Make sure that the tube is empty.
2. Turn on **Light** of the Rat Trap Camera.
3. Watch **ToF Distance**. If the value changes by more than a few millimeters, do not use the light while the trap is armed.

## Take pictures

1. In Home Assistant, create an automation.
2. Open the three-dot menu and select **Edit in YAML**.
3. Paste this text:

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

The camera always keeps one old picture. For this reason, the automation takes a first picture and then overwrites it.

The pictures are in **Media → My media → rat_trap**. They are turned by 90 degrees, because of the position of the camera on the tube. Home Assistant does not delete old pictures.

### Send the picture to your phone

1. Add the automation below.
2. Replace `notify.mobile_app_your_phone` with the notify action of your phone.
3. Turn off **Caught a rodent** in the [alerts](../software/home-assistant.md#alerts), so that you do not get two messages.

If the camera is offline, the message has no picture.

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

### Show the picture on the dashboard

1. Take a picture first, because the file must exist.
2. Add the integration **Local file** with the file path `/media/rat_trap/last.jpg`.
3. Change the entity ID of the new camera to `camera.trap_last_picture`.
4. Add this text below the other cards of the [dashboard](../software/home-assistant.md#dashboard), with the same indentation:

```yaml
  - type: picture-entity
    entity: camera.trap_last_picture
    name: Last picture
    show_state: false
```

### What to expect

- The camera takes the picture about one second after something enters the tube. If the vacuum starts sooner, the rodent may already be gone.
- The pictures have strange colors or no colors, because the light is infrared. Rats and mice can hardly see this light.

## Use the camera as a Bluetooth sensor

The camera also sends nearby Bluetooth signals to Home Assistant. This function is called a Bluetooth proxy. Home Assistant finds the proxy by itself after you add the camera. The proxy only listens. It cannot connect to Bluetooth devices.

[Bermuda](https://github.com/agittins/bermuda) is a separate integration. It uses these signals to find the room of a phone or a tag:

1. Install Bermuda. Follow the instructions on its own page.
2. Open **Settings → Devices & services → ESPHome** and give **Rat Trap Camera** an area. Bermuda reports that area.

One proxy only shows whether a device is near the trap. To tell rooms apart, you need proxies in several rooms.

To turn this function off, delete `esp32_ble_tracker` and `bluetooth_proxy` from `esphome/rat-trap-camera.yaml`. Then load the firmware again.
