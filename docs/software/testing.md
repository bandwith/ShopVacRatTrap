---
title: Testing Guide
---

Do these tests after you assemble the trap and after each firmware change. Read the [Safety Guidelines](../getting-started/safety.md) first.

You need a lamp with an ordinary plug and a bulb of 40W or more. Do not use a small LED bulb. With a small bulb, the trap reports "Vacuum did not start" and disarms itself after each run.

If a stop test fails, do not use the trap.

## 1. Start-up

1. Turn off the cord switch.
2. Plug the lamp into the trap, and turn on the lamp's own switch.
3. Plug the power cord into a GFCI outlet.
4. Turn on the cord switch.

Then check these results:

- [ ] The lamp stays off
- [ ] The light on the Atom Lite turns green
- [ ] The display shows **ARMED**, and changes to **STATISTICS** and back every 8 seconds
- [ ] The web page of the trap opens without a login
- [ ] After you press **Run Diagnostics** and log in (user name `admin`), **Last Fault** still shows "none"

## 2. Sensors

:::danger[Turn off the cord switch and unplug the trap before you reach into the tube]
Do this each time you put an object into the tube or take it out. Do not connect the vacuum before section 5, "Vacuum".
:::

1. Press the button on the Atom Lite to disarm the trap. The light turns blue.
2. Make sure that the tube is empty. [Set the far bound](../hardware/sensor-logic.md#set-the-far-bound).
    - [ ] **ToF Distance** shows about 70mm
    - [ ] **Tube Occupied** is off
3. Turn off the cord switch and unplug the trap.
4. Fill a small bottle with warm water. Put the bottle in the tube, in front of the sensors.
5. Plug in the trap and turn on the cord switch. The light turns blue again.
    - [ ] **ToF Distance** shows a lower value
    - [ ] **IR Presence** and **Tube Occupied** are on
6. Turn off the cord switch and unplug the trap. Then take the bottle out.
7. Plug in the trap and turn on the cord switch.

## 3. Stop tests

Press the button on the Atom Lite to arm the trap. The light turns green. **Manual Trigger** turns the lamp on for the vacuum runtime.

1. Press **Manual Trigger** and wait.
    - [ ] The lamp turns off by itself
2. Press **Manual Trigger** again. Press the button on the Atom Lite while the lamp is on.
    - [ ] The lamp turns off immediately, and the light turns blue
3. Press **Manual Trigger** while the light is blue.
    - [ ] Nothing happens
4. Press the button on the Atom Lite to arm the trap. Press **Manual Trigger**. Turn off the cord switch while the lamp is on.
    - [ ] Everything turns off immediately
5. Turn on the cord switch.
    - [ ] The light turns blue, and **Last Fault** shows "Restarted during a run"

## 4. Detection

The trap is still disarmed.

**Test with a warm object:**

1. Turn off the cord switch and unplug the trap.
2. Put the bottle with warm water in the tube, in front of the sensors.
3. Plug in the trap and turn on the cord switch.
4. Arm the trap. The trap waits for the **Cooldown Period** first (default 30 seconds).
    - [ ] The lamp stays off during the cooldown, and then turns on
    - [ ] **Last Fault** shows "Tube not clear", because the bottle is still there

**Test with a cold object:**

1. Turn off the cord switch and unplug the trap.
2. Replace the warm bottle with a cold bottle.
3. Plug in the trap and turn on the cord switch. The light is blue, because the fault disarmed the trap.
4. Arm the trap and wait for the cooldown.
    - [ ] The light is green, and the lamp stays off
5. Turn off the cord switch and unplug the trap. Then take the bottle out.
6. Plug in the trap and turn on the cord switch.

**Test without a load:**

1. Turn off the lamp at its own switch.
2. Look at the light on the Atom Lite. If it is blue, press the button to arm the trap. If it is green, do not press the button.
3. Press **Manual Trigger**.
    - [ ] **Last Fault** shows "Vacuum did not start", and the light turns blue
    - [ ] **Capture Count** does not change
4. Wait 5 seconds. Turn the cord switch off and on.
    - [ ] The light is blue again, and **Last Fault** shows the same text

**Test with a blocked tube:**

1. Turn on the lamp at its own switch.
2. Turn off the cord switch and unplug the trap.
3. Put an object in the tube, in front of the sensors.
4. Plug in the trap and turn on the cord switch.
5. Arm the trap and press **Manual Trigger**.
    - [ ] About 10 seconds after the run, **Last Fault** shows "Tube not clear"
6. Turn off the cord switch and unplug the trap. Then take the object out.

## 5. Vacuum

1. Read the label of the vacuum. It must show 120V, and 8A or less.
2. Make sure that the cord switch is off and the trap is unplugged.
3. Unplug the lamp. Plug the vacuum into the trap, and turn on the vacuum's own switch.
4. Plug in the trap and turn on the cord switch.
5. Arm the trap and press **Manual Trigger**.
    - [ ] The vacuum starts, and stops by itself
    - [ ] **Vacuum Power** stays under 1000W, and the trap reports no fault
6. Press **Manual Trigger** again. Turn off the cord switch while the vacuum is on.
    - [ ] The vacuum stops
7. Turn on the cord switch and arm the trap. Do ten runs.
    - [ ] The socket and the plugs are not hot

If a stop test fails, do not use the trap.
