# Sensor Logic

The trap fires by itself only when **both** signals agree for a full second:

| Signal | Sensor | Counts when |
|--------|--------|-------------|
| Distance | ToF Unit (VL53L0X) | The reading is between the near and far bounds (default 10-80mm) |
| Body heat | TMOS PIR Unit (STHS34PF80) | Presence is detected |

**Manual Trigger** ignores the sensors and the cooldown: it starts the vacuum whenever the trap is armed.

The rule is **Rodent Detected** in `esphome/packages/rat-trap-base.yaml`. Gaps of up to half a second do not matter, because dark fur makes the distance reading drop out. It has not been tested with real rodents yet.

!!! warning "A hand or a pet sets it off too"
    Anything warm in front of the sensors counts. Disarm the trap before you reach in.

Earlier versions also needed a shake of the tube. A mouse is far too light to shake these parts that hard, so the trap would have missed it.

## Set the far bound

The ToF sensor looks across the tube, which is 95mm wide inside, so it sees the opposite wall when the trap is empty. Read **ToF Distance** with the trap empty and set **Detection Far Bound** about 20mm below that. Otherwise the distance signal is always on. **Tube Occupied** must be off when the trap is empty.

## What happens when it fires

1. Both signals agree for a second, the trap is armed and the cooldown has passed.
2. The vacuum runs for the set time (default 8 seconds). If the power meter shows that it did not start, the trap reports a fault and disarms.
3. The trap checks that the tube is clear. If something is still in front of the sensors after 10 seconds, it reports a fault and disarms, so it does not fire again by itself. Otherwise **Capture Count** goes up by one.
4. The trap waits before it can fire again (default 30 seconds, counted from the start of the run). The same wait starts when you arm it.

If the trap misses, see [Troubleshooting](../reference/troubleshooting.md).
