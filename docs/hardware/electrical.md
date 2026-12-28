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

## Pins of the Atom Lite

| GPIO | Function |
|------|----------|
| **23** | Vacuum relay (high = on). A resistor in the socket holds it off |
| 22 | Power meter (HLW8032, 4800 baud) |
| 26 / 32 | I2C SDA / SCL, on the Grove port |
| 39 | Button |
| 27 | Status light |

Use the Grove port **on the Atom Lite**. The socket's own Grove port is directly below it, looks the same and is connected to the relay: leave it empty.

## What the firmware protects

| Situation | Reaction |
|-----------|----------|
| More than 1000W for 2 seconds | Vacuum off, trap disarmed, fault reported |
| More than 30W for 5 seconds with the relay off | Relay is stuck: trap disarmed, fault reported. **Only the cord switch stops the vacuum** |
| Less than 30W at the end of a run | Vacuum did not start: trap disarmed, fault reported, no capture counted |
| Controller restarts | Relay stays off, and detection is blocked for the cooldown time |
| A sensor is missing or stops answering | Its signal turns off within a second, so the trap does not fire |

The meter uses M5Stack's conversion factors but is not calibrated, so treat its readings as approximate.
