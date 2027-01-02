---
title: Your First Detection
---

In this tutorial, the trap detects your hand at your desk. You use only USB power. You need no mains power, no vacuum, and no printed parts. You learn what each sensor does before you build the trap.

:::danger[Keep the Atom Lite off the socket]
Leave the Atom Socket and the power cord in their boxes. Never connect the Atom Lite to a computer while it is on a socket that has power.
:::

:::note[Nobody tried these steps on hardware yet]
We wrote these steps from the firmware code. If your trap behaves differently, please [open an issue](https://github.com/bandwith/ShopVacRatTrap/issues/new).
:::

You need these [parts](../hardware/bom.md):

- The Atom Lite, from the Atom Socket kit
- The hub, the ToF unit, and the TMOS PIR unit, with their short cables
- The 100cm Grove cable
- A computer with a USB-C data cable
- A 2.4GHz WiFi network

## 1. Load the firmware

Do steps 1 to 3 of the [Installation Guide](../software/installation.md). Then come back to this page.

After about 10 seconds, the light on the Atom Lite turns **yellow**. This is correct. The firmware runs, but it cannot find its sensors.

## 2. Connect the sensors

1. Unplug the USB cable. The trap looks for its sensors only when it starts.
2. Plug the 100cm cable into the Atom Lite and into the single input of the hub.
3. Plug the two sensor units into the outputs of the hub, in any order.
4. Put the ToF and TMOS PIR units side by side on the desk. Point the sensors up, and keep the space above them clear.
5. Plug in the USB cable.
6. Wait until the light turns **green** and stays green. The trap is now armed.
7. Press the button on the Atom Lite. The light turns **blue**. The trap is now disarmed, so you can test the sensors safely.

## 3. Open the web page

1. Connect your computer or phone to the same WiFi network as the trap.
2. Open <http://rat-trap.local>. If the page does not open, use the IP address from the log on your computer.
3. Press **Run Diagnostics**. Your browser asks for a login, because every control needs it. To read the page, you need no login.
4. Enter the user name `admin` and the `web_password` from your `secrets.yaml`.
5. Read **Last Fault**. It shows this text:

```
Not responding: power meter
```

The power meter is in the socket, so this message is correct here.

If the message also names a sensor unit, unplug the USB cable. Push the plugs of that unit in firmly. Then plug in the USB cable again.

## 4. Watch the two sensors

1. Hold your hand flat, about 5cm above the ToF unit. Move your hand up and down. **ToF Distance** shows the distance to your hand in millimeters.
2. Hold your hand above the TMOS PIR unit. **IR Presence** turns on, because your hand is warm. If it stays off, move your hand closer.
3. Take your hand away. After a few seconds, **Tube Occupied** turns off.

The light stays blue during this step. A disarmed trap reads its sensors, but it never starts the vacuum.

## 5. Make both sensors agree

1. Press the button on the Atom Lite. The light turns green.
2. Take your hand away and wait 30 seconds. The trap ignores all sensors during this time.
3. Hold one hand about 5cm above **both** units. Keep your hand still.
4. After about one second, the light turns **red**. Take your hand away.

Red means that the trap turned the vacuum on. There is no vacuum here, so nothing else happens. About 9 seconds later, the light turns green again.

**Capture Count** stays the same. The power meter is in the socket. Without the meter, the trap cannot tell that a vacuum ran.

The trap just caught you.

:::tip[If the light turns blue instead]
Your hand was probably still above the sensors after the run. The trap then shows "Tube not clear" in **Last Fault** and disarms itself. Press the button on the Atom Lite, wait 30 seconds, and try again.
:::

## 6. Stop the trap yourself

1. Press **Manual Trigger** on the web page. The light turns red immediately. This control does not use the sensors.
2. Press the button on the Atom Lite before the run ends. The light turns **blue**. The run stops and the trap is disarmed. **Capture Count** does not change.
3. Press **Manual Trigger** again. Nothing happens, because the trap is disarmed.
4. Press the button on the Atom Lite again. The light turns green and the trap is armed.

On the finished trap, this button is not the emergency stop. The emergency stop is the switch on the power cord. That switch works even if the firmware crashed.

## 7. Finish

Unplug the USB cable.

You loaded the firmware and tested both sensors. You also saw the main rule of the trap: distance and body heat must agree.

## Next steps

- Build the trap: [Assembly Guide](../hardware/assembly.md)
- Test the trap, first with a lamp: [Testing Guide](../software/testing.md)
- Learn why the trap uses two signals, and how to set them: [Sensor Logic](../hardware/sensor-logic.md)
