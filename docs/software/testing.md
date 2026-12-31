# Testing Guide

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
- [ ] The web page of the trap opens (user name `admin`)
- [ ] After you press **Run Diagnostics**, **Last Fault** still shows "none"

## 2. Sensors

- [ ] **ToF Distance** shows about 70mm when the tube is empty. The value is lower when you put an object inside
- [ ] The far bound is set as described in [Sensor Logic](../hardware/sensor-logic.md#set-the-far-bound)
- [ ] **IR Presence** turns on for a warm hand
- [ ] **Tube Occupied** is off when the tube is empty

!!! danger "Disarm the trap before you put a hand in the tube"
    Press the button on the Atom Lite. The light turns blue. Keep the vacuum unplugged until step 5.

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

1. Fill a small bottle with warm water. Put the bottle in the tube, in front of the sensors.
2. Take your hand out of the tube.
3. Arm the trap. The trap waits for the **Cooldown Period** first (default 30 seconds).
    - [ ] The lamp stays off during the cooldown, and then turns on
    - [ ] **Last Fault** shows "Tube not clear", because the bottle is still there

**Test with a cold object:**

1. The fault disarmed the trap. Make sure that the light is blue.
2. Replace the warm bottle with a cold bottle. Take your hand out of the tube.
3. Arm the trap and wait for the cooldown.
    - [ ] The light is green, and the lamp stays off
4. Turn off the cord switch and unplug the trap. Then take the bottle out.
5. Plug in the trap and turn on the cord switch.

**Test without a load:**

1. Turn off the lamp at its own switch.
2. Make sure that the light on the Atom Lite is green. Press **Manual Trigger**.
    - [ ] **Last Fault** shows "Vacuum did not start", and the light turns blue
    - [ ] **Capture Count** does not change
3. Wait 5 seconds. Turn the cord switch off and on.
    - [ ] The light is blue again, and **Last Fault** shows the same text

**Test with a blocked tube:**

1. Turn on the lamp at its own switch.
2. Put an object in front of the sensors. Take your hand out of the tube.
3. Arm the trap and press **Manual Trigger**.
    - [ ] About 10 seconds after the run, **Last Fault** shows "Tube not clear"
4. Turn off the cord switch and unplug the trap. Then take the object out.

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
