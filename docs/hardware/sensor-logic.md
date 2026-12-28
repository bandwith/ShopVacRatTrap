# Sensor Logic

The trap fires by itself only when **all three** signals agree at the same moment:

| Signal | Sensor | Counts when |
|--------|--------|-------------|
| Distance | ToF Unit (VL53L0X) | The reading is between the near and far bounds (default 10-80mm) |
| Body heat | TMOS PIR Unit (STHS34PF80) | Presence is detected |
| Vibration | 6-DoF Unit (BMI270) | Acceleration is above the threshold (default 12 m/s²; gravity alone is 9.8) |

**Manual Trigger** ignores the sensors and the cooldown: it starts the vacuum whenever the trap is armed.

The rule is `is_rodent_detected` in `esphome/packages/detection_logic.h`. It favors missing a rodent over a false trigger. It has not been tested with real rodents yet.

## Set the far bound

The ToF sensor looks across the tube, which is 95mm wide inside, so it sees the opposite wall when the trap is empty. Read **ToF Distance** with the trap empty and set **Detection Far Bound** about 20mm below that. Otherwise the distance signal is always on. **Tube Occupied** must be off when the trap is empty.

## What happens when it fires

1. All three signals agree, the trap is armed and the cooldown has passed.
2. The vacuum runs for the set time (default 8 seconds). If the power meter shows that it did not start, the trap reports a fault and disarms.
3. The trap checks that the tube is clear. If something is still in front of the sensors after 10 seconds, it reports a fault and disarms, so it does not fire again by itself. Otherwise **Capture Count** goes up by one.
4. The trap waits before it can fire again (default 30 seconds, counted from the start of the run).

If the trap misses, lower the vibration threshold first. See [Troubleshooting](../reference/troubleshooting.md).
