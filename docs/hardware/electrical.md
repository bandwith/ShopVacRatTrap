# Electrical Design

There is **no mains wiring to build**. The [Atom Socket](https://docs.m5stack.com/en/atom/atom_socket) holds the relay, the 5V supply, a fuse and a power meter in one closed case.

```
Wall outlet (GFCI, 120V)
└─ power cord with switch = emergency stop
   └─ Atom Socket (in the trap's cradle)
      ├─ outlet → shop vacuum (its own switch left ON)
      └─ Atom Lite → Grove cable → hub → three sensors
```

## Limits

| Item | Value |
|------|-------|
| Supply | 100-120V AC. There is no 230V version of this design |
| Vacuum | 1000W recommended maximum, about 8A at 120V |
| Relay | 10A |
| Fuse | 15A, inside the socket |
| Power cord | 13A, 16AWG |

M5Stack gives no motor rating, and a vacuum draws a short surge when it starts. Smaller is better. Read [which vacuum you can use](../getting-started/safety.md#vacuum), including the note on the ground pin.

M5Stack's schematic shows the low-voltage side separated from the mains by the supply module, an optocoupler and the relay, so the Grove cable is safe to touch.

## 5V budget

| Load | Highest current |
|------|-----------------|
| Atom Lite, WiFi sending (370mA) and status light | about 0.4A |
| Relay coil | up to 0.2A, estimated |
| Sensors and hub | about 0.05A |
| **Trap** | **about 0.65A** |
| Camera, WiFi sending | about 0.4A |
| Camera light, full white | about 0.1A |
| **Trap and camera** | **about 1.15A** |

The socket's supply module gives about **1A**. That leaves a third spare for the trap alone, but it is too small for the camera as well, so the [camera](camera.md) has its own USB charger.

M5Stack publishes no 5V rating. The 1A is from a shop listing of a module with nearly the same part number as in the socket's schematic. The WiFi figures are from the chips' datasheets; the rest is estimated, nothing was measured. The [AtomS3R](screen.md) should need about as much as the Atom Lite.

## Pins

| Atom Lite | [AtomS3R](screen.md) | Function |
|-----------|---------|----------|
| **GPIO23** | **GPIO7** | Vacuum relay (high = on). A resistor in the socket holds it off |
| GPIO22 | GPIO5 | Power meter (HLW8032, 4800 baud) |
| GPIO26 / 32 | GPIO2 / 1 | I2C SDA / SCL, on the Grove port |
| GPIO39 | GPIO41 | Button |
| GPIO27 | - | Status light |
| - | GPIO14, 15, 21, 42, 48 | Screen |
| - | GPIO45 / 0 | Inner I2C bus, for the screen's backlight |

Use the Grove port **on the controller**. The socket's own Grove port is directly below it, looks the same and is connected to the relay: leave it empty.

## What the firmware protects

| Situation | Reaction |
|-----------|----------|
| More than 1000W for 2 seconds | Vacuum off, trap disarmed, fault reported |
| More than 30W for 5 seconds with the relay off | Relay is stuck: trap disarmed, fault reported. **Only the cord switch stops the vacuum** |
| Less than 30W at the end of a run | Vacuum did not start: trap disarmed, fault reported, no capture counted |
| Controller restarts | Relay stays off, and detection is blocked for the cooldown time |
| A sensor is missing or stops answering | Its signal turns off within a second, so the trap does not fire |

The meter's conversion factors follow from the socket's schematic and the [HLW8032 datasheet](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/datasheet/atombase/atom_socket/DS_HLW8032_CN.pdf) (Chinese). The readings were not checked against another meter, so treat them as approximate.
