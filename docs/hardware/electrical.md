# Electrical Design

There is **no mains wiring to build**. The [Atom Socket](https://docs.m5stack.com/en/atom/atom_socket) holds the relay, the 5V supply, a fuse and a power meter in one closed case.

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
| Atom Lite or AtomS3 Lite, WiFi sending | about 0.3A |
| Relay coil (56Ω) | 0.09A |
| Sensors and hub | about 0.05A |
| Display | about 0.06A |
| **Trap** | **about 0.5A** |
| Camera, WiFi sending | about 0.35A |
| Camera's infrared lights | about 0.05A |
| **Trap and camera** | **about 0.9A** |

The socket's supply module gives about **1A**, so it can also run the [camera](camera.md). The total only occurs if both WiFi radios send while the relay is on. If the supply is overloaded, the controller restarts and the relay turns off.

M5Stack publishes no 5V rating. The 1A is from a shop listing of a module with nearly the same part number as in the socket's schematic. The WiFi figures are from the chips' datasheets (350 to 370mA at 3.3V), converted to 5V at an assumed 85% efficiency. Nothing was measured. A 1A fuse in the AtomS3 Lite, which resets itself, protects its USB-C socket.

## Pins

| Atom Lite | [AtomS3 Lite](camera.md) | Function |
|-----------|---------|----------|
| **GPIO23** | **GPIO7** | Vacuum relay (high = on). A resistor in the socket holds it off |
| GPIO22 | GPIO5 | Power meter (HLW8032, 4800 baud) |
| GPIO26 / 32 | GPIO2 / 1 | I2C SDA / SCL, on the Grove port |
| GPIO39 | GPIO41 | Button |
| GPIO27 | GPIO35 | Status light |

Use the Grove port **on the controller**. The socket's own Grove port is directly below it, looks the same and is connected to the relay: leave it empty.

## What the firmware protects

| Situation | Reaction |
|-----------|----------|
| More than 1000W for 2 seconds | Vacuum off, trap disarmed, fault reported |
| More than 30W for 5 seconds with the relay off | Relay is stuck: trap disarmed, fault reported. **Only the cord switch stops the vacuum** |
| Less than 30W at the end of a run | Vacuum did not start: trap disarmed, fault reported, no capture counted |
| The power meter stops answering | Yellow and a fault after 15 seconds, because the three checks above no longer work. The trap still fires, but does not count the catches once the meter has been silent for 5 seconds |
| Controller restarts | Relay stays off, and detection is blocked for the cooldown time |
| A sensor is missing or stops answering | The trap stops firing within 3 seconds. After 10 seconds it shows yellow and reports a fault, and every hour it restarts to look for the sensor again |

The meter's conversion factors follow from the socket's schematic and the [HLW8032 datasheet](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/datasheet/atombase/atom_socket/DS_HLW8032_CN.pdf) (Chinese). The readings were not checked against another meter, so treat them as approximate.
