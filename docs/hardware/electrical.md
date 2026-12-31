---
title: Electrical Design
---

You build **no mains wiring**. The [Atom Socket](https://docs.m5stack.com/en/atom/atom_socket) contains the relay, the 5V supply, a fuse, and a power meter in one closed case.

```
Wall outlet (GFCI, 120V)
└─ power cord with switch = emergency stop
   └─ Atom Socket (in the trap's cradle)
      ├─ outlet → shop vacuum (its own switch left ON)
      └─ Atom Lite → Grove cable → hub → two sensors and the display
```

## Limits

| Item | Value |
|------|-------|
| Supply | 100-120V AC. This design has no 230V version |
| Vacuum | Recommended maximum of 1000W, about 8A at 120V |
| Relay | 10A |
| Fuse | 15A, inside the socket |
| Power cord | 13A, 16AWG |

M5Stack gives no motor rating. A vacuum draws a short surge when it starts, so a smaller vacuum is better. Read [which vacuum you can use](../getting-started/safety.md#vacuum), including the ground test.

M5Stack's schematic separates the low-voltage side from the mains. The supply module, an optocoupler (a part that passes a signal as light), and the relay make this separation. For this reason, you can safely touch the Grove cable.

## 5V budget

| Load | Highest current |
|------|-----------------|
| Atom Lite or AtomS3 Lite, WiFi sending | about 0.3A |
| Relay coil (56Ω) | 0.09A |
| Sensors and hub | about 0.05A |
| Display | about 0.06A |
| **Trap** | **about 0.5A** |
| Camera, WiFi sending | about 0.35A |
| Camera's infrared lights | about 0.05A |
| **Trap and camera** | **about 0.9A** |

The supply module of the socket gives about **1A**, so it can also power the [camera](camera.md). The trap reaches the total only if both WiFi radios send while the relay is on. If the load is too high, the controller restarts and the relay turns off.

These numbers are estimates. Nobody measured them:

- M5Stack publishes no 5V rating. The 1A comes from a shop listing of a module. Its part number is nearly the same as the one in the socket's schematic.
- The WiFi numbers come from the datasheets of the chips (350 to 370mA at 3.3V). We converted them to 5V with an assumed efficiency of 85%.

A 1A fuse in the AtomS3 Lite protects its USB-C socket. This fuse resets itself.

## Pins

| Atom Lite | [AtomS3 Lite](camera.md) | Function |
|-----------|---------|----------|
| **GPIO23** | **GPIO7** | Vacuum relay (high = on). A resistor in the socket holds it off |
| GPIO22 | GPIO5 | Power meter (HLW8032, 4800 baud) |
| GPIO26 / 32 | GPIO2 / 1 | I2C SDA / SCL, on the Grove port |
| GPIO39 | GPIO41 | Button |
| GPIO27 | GPIO35 | Status light |

Use the Grove port **on the controller**. The Grove port on the socket is directly below it and looks the same. That port connects to the relay, so leave it empty.

## What the firmware protects

| Situation | Reaction |
|-----------|----------|
| The vacuum draws more than 1000W for 2 seconds | The trap stops the vacuum, disarms itself, and reports a fault |
| The vacuum draws more than 30W for 5 seconds while the relay is off | The relay is stuck. The trap disarms itself and reports a fault. **Only the cord switch stops the vacuum** |
| The vacuum draws less than 30W at the end of a run | The vacuum did not start. The trap disarms itself, reports a fault, and counts no capture |
| The power meter worked before, but does not answer now | After 5 seconds, the trap stops counting captures. After 15 seconds, the trap reports a fault, because the three checks above do not work. The light turns yellow when the vacuum is off. The trap still starts the vacuum |
| The power meter never answered on this controller | The trap reports **no fault**, and the light stays green. The three checks above do not work, and the trap counts no captures. The trap still starts the vacuum. To find this problem, press **Run Diagnostics** |
| The controller restarts | The relay stays off. The trap ignores the sensors for the cooldown period |
| A sensor is missing or does not answer | Within 3 seconds, the trap stops reacting to the sensors. After 10 seconds, the trap reports a fault. The light turns yellow when the vacuum is off. The trap restarts every hour to look for the sensor again |

The conversion factors of the meter come from the socket's schematic and the [HLW8032 datasheet](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/datasheet/atombase/atom_socket/DS_HLW8032_CN.pdf) (Chinese). Nobody compared the readings with another meter, so treat them as approximate.
