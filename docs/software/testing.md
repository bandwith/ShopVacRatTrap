# Testing Guide

Do this after assembly and after every firmware change. Read the [Safety Guidelines](../getting-started/safety.md) first. You need a lamp with an ordinary plug and a bulb of 40W or more. With a smaller LED bulb the trap reports "Vacuum did not start" after each run, and you have to press the button to arm it again.

## 1. Start-up

Plug the lamp into the trap and the cord into a GFCI outlet, then turn on the cord switch.

- [ ] The lamp stays off
- [ ] The light on the Atom Lite turns green
- [ ] The display says **ARMED** and changes to **STATISTICS** every 8 seconds
- [ ] The trap's web page opens (user `admin`)
- [ ] **Run Diagnostics** leaves **Last Fault** at "none"

## 2. Sensors

- [ ] **ToF Distance** shows about 70mm when empty and drops when you put an object inside
- [ ] The far bound is set as described in [Sensor Logic](../hardware/sensor-logic.md)
- [ ] **IR Presence** turns on for a warm hand
- [ ] **Tube Occupied** is off when the tube is empty

## 3. Stopping

Press **Manual Trigger** for each of these. The lamp turns on for the vacuum runtime.

- [ ] It turns off by itself
- [ ] Pressing the Atom Lite button turns it off at once, and the light turns blue
- [ ] **Manual Trigger** does nothing while the light is blue

Press the button to arm the trap again, press **Manual Trigger** and check that the lamp is on. Then use the cord switch.

- [ ] The cord switch turns everything off at once
- [ ] When you switch it on again, the light turns blue and **Last Fault** says "Restarted during a run"

## 4. Detection

The trap is still disarmed. Fill a small bottle with warm water, put the bottle in the tube in front of the sensors and take your hand out. Arm the trap again. It waits for the **Cooldown Period** before it can fire, 30 seconds if you did not change it.

- [ ] The lamp stays off during the cooldown, then turns on
- [ ] **Last Fault** says "Tube not clear", because the bottle is still there

The fault has disarmed the trap. Put a cold bottle in instead, take your hand out, arm the trap and wait for the cooldown again.

- [ ] The light is green and the lamp stays off

Switch off at the cord and unplug the trap, then take the bottle out. Turn the power back on.

Now switch the lamp off at its own switch, arm the trap and press **Manual Trigger**.

- [ ] **Last Fault** says "Vacuum did not start", the light turns blue and **Capture Count** does not change
- [ ] Wait 5 seconds, then turn the cord switch off and on: the light is blue again and **Last Fault** still says the same

Switch the lamp on, arm the trap, press **Manual Trigger** and leave an object in front of the sensors.

- [ ] **Last Fault** says "Tube not clear" about 10 seconds after the run

## 5. Vacuum

Check the label: 120V and 8A or less. Switch the trap off at the cord and unplug it. Plug the vacuum in instead of the lamp and leave its switch on. Turn the power on again, arm the trap and press **Manual Trigger**.

- [ ] It runs and stops by itself
- [ ] **Vacuum Power** stays under 1000W and no fault appears
- [ ] The cord switch stops it
- [ ] After ten runs, the socket and plugs are not hot

If any of the stop tests fail, do not use the trap.
