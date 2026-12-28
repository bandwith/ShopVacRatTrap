# Your First Detection

In this tutorial you make the trap detect your hand and "fire", at your desk. It runs on USB power only: no mains, no vacuum and no printed parts. You will see what each sensor does before you build anything around it.

!!! danger "Keep the Atom Lite off the socket"
    Leave the Atom Socket and the power cord in their boxes. Never connect the Atom Lite to a computer while it sits on a socket that is plugged in.

!!! note "Not tried on hardware yet"
    These steps follow from the firmware's code, but nobody has done them with real parts. If something behaves differently, please [open an issue](https://github.com/bandwith/ShopVacRatTrap/issues/new).

You need these [parts](../hardware/bom.md):

- Atom Lite, from the Atom Socket kit
- Hub, ToF, TMOS PIR and 6-DoF units with their short cables
- The 100cm Grove cable
- A computer with a USB-C data cable, and a 2.4GHz WiFi network

## 1. Load the firmware

Follow steps 1 to 3 of the [Installation Guide](../software/installation.md), then come back here.

The light on the Atom Lite is now **yellow**. That is right: the firmware runs, but it cannot find the body heat sensor.

## 2. Connect the sensors

1. Unplug the USB cable. The trap looks for its sensors only when it starts.
2. Plug the 100cm cable into the Atom Lite and into the hub's single input.
3. Plug the three sensor units into the hub's outputs, in any order. Use a 20cm cable for the 6-DoF unit, so that you can move it.
4. Lay the ToF and TMOS PIR units side by side on the desk, with their sensors facing up and nothing above them.
5. Plug the USB cable back in.

After a few seconds the light turns **green**: the trap is armed.

## 3. Open the web page

On the same WiFi network, open <http://rat-trap.local>. The user name is `admin` and the password is the `web_password` you chose. If the page does not open, use the IP address from the log on your computer.

Press **Run Diagnostics** and look at **Last Fault**. It should say:

```
Not responding: power meter
```

The power meter is in the socket, so it is meant to be missing here. If a sensor unit is named too, unplug the USB cable, push its plugs in firmly and plug it in again.

## 4. Watch two sensors

Hold your hand flat, about 5cm above the ToF unit, and move it up and down.

- **ToF Distance** follows your hand, in millimeters.

Now hold it above the TMOS PIR unit.

- **IR Presence** turns on, because your hand is warm. If it stays off, move your hand a little closer.

Take your hand away. After about two seconds **Tube Occupied** turns off.

The light stayed green all the time. Two signals are not enough: the third one, vibration, was missing. It has no reading of its own on the web page, so you will see it at work in the next step.

## 5. Make all three agree

Wait until the trap has been on for at least 30 seconds. It ignores all signals during this cooldown.

1. Hold one hand about 5cm above **both** the ToF and the TMOS PIR unit.
2. With the other hand, pick up the 6-DoF unit and shake it briefly.
3. The light turns **red**. Take your hands away.

Red means the trap has switched the vacuum on. There is no vacuum here, so nothing else happens. After 8 seconds the light turns green again, and a moment later **Capture Count** goes up by one.

You have just been caught.

!!! tip "The light turned blue instead?"
    Your hand was probably still there after the run. The trap then reports "Tube not clear" in **Last Fault** and disarms. Press the button on the Atom Lite, wait 30 seconds and try again.

## 6. Stop it yourself

1. Press **Manual Trigger** on the web page. The light turns red at once, without any sensor.
2. Press the button on the Atom Lite before the 8 seconds are over.

The light turns **blue**: the run has stopped and the trap is disarmed. **Capture Count** did not change. Press **Manual Trigger** again, and nothing happens.

Press the button once more. The light is green and the trap is armed.

On the finished trap this button is handy, but it is not the emergency stop. That is the switch on the power cord, which works even if the firmware has crashed.

## 7. Clean up

Set **Capture Count** back to 0 and unplug the USB cable.

You have loaded the firmware, checked every sensor and seen the rule the trap lives by: distance, body heat and vibration must agree at the same moment.

## Where to go next

- Build the trap: [Assembly Guide](../hardware/assembly.md)
- Then test it, first with a lamp: [Testing Guide](../software/testing.md)
- Why three signals, and how to set them for the tube: [Sensor Logic](../hardware/sensor-logic.md)
