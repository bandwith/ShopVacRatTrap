# Testing Guide

Do this after assembly and after every firmware change. Read the [Safety Guidelines](../getting-started/safety.md) first. You need a lamp with an ordinary plug.

## 1. Start-up

Plug the lamp into the trap and the cord into a GFCI outlet, then turn on the cord switch.

- [ ] The lamp stays off
- [ ] The light on the Atom Lite turns green
- [ ] The trap's web page opens (user `admin`)
- [ ] **Run Diagnostics** leaves **Last Fault** at "none"

## 2. Sensors

- [ ] **ToF Distance** shows about 100mm when empty and drops when you put an object inside
- [ ] The far bound is set as described in [Sensor Logic](../hardware/sensor-logic.md)
- [ ] **IR Presence** turns on for a warm hand

## 3. Stopping

Press **Manual Trigger** for each of these. The lamp turns on for the vacuum runtime.

- [ ] It turns off by itself
- [ ] Pressing the Atom Lite button turns it off at once, and the light turns blue
- [ ] **Manual Trigger** does nothing while the light is blue
- [ ] The cord switch turns everything off at once

## 4. Detection

Arm the trap, put a warm hand in the tube in front of the sensors and tap the tube.

- [ ] The lamp turns on only when hand and tap come together

## 5. Vacuum

Check the label: 120V and 8A or less. Plug the vacuum in instead of the lamp, leave its switch on, and press **Manual Trigger**.

- [ ] It runs and stops by itself
- [ ] **Vacuum Power** stays under 1000W and no fault appears
- [ ] The cord switch stops it
- [ ] After ten runs, the socket and plugs are not hot

If any of the stop tests fail, do not use the trap.
