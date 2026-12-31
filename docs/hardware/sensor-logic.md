# Sensor Logic

The trap fires by itself only when **both** signals agree:

| Signal | Sensor | Counts when |
|--------|--------|-------------|
| Distance | ToF Unit (VL53L0X) | Two readings in a row are below the far bound (default 50mm). It then counts for 2 more seconds |
| Body heat | TMOS PIR Unit (STHS34PF80) | Presence is detected for 0.3 seconds |

**Manual Trigger** ignores the sensors and the cooldown: it starts the vacuum whenever the trap is armed.

The rule is **Rodent Detected** in `esphome/packages/rat-trap-base.yaml`. The distance signal is held because a mouse walks through the narrow beam in a fraction of a second. The heat sensor sits 55mm further in and has a much wider view, so it sees the mouse a little later and longer. The first sensor sits 263mm from the opening, so that even a large rat is completely inside when the vacuum starts. The rule has not been tested with real rodents yet.

!!! warning "A hand or a pet sets it off too"
    Anything warm in front of the sensors counts. Disarm the trap before you reach in.

Earlier versions also needed a shake of the tube. A mouse is far too light to shake these parts that hard, so the trap would have missed it.

## Set the far bound

The ToF sensor looks across the tube, so it sees the opposite wall when the trap is empty, about 70mm away. Read **ToF Distance** with the trap empty and set **Detection Far Bound** about 20mm below that. Otherwise the distance signal is always on. **Tube Occupied** must be off when the trap is empty.

## What happens when it fires

1. Both signals agree, the trap is armed and the cooldown has passed.
2. The vacuum runs for the set time (default 8 seconds). If the trap restarts or loses power during the run, it reports a fault and disarms when it is back. If the power meter shows that it did not start, the trap reports a fault and disarms.
3. The trap checks that the tube is clear. If something is still in front of the sensors after 10 seconds, or a sensor does not answer, it reports a fault and disarms, so it does not fire again by itself. Otherwise **Capture Count** goes up by one, unless the power meter was silent for 5 seconds or a sensor for more than a second during the run.
4. The trap waits before it can fire again (default 30 seconds, counted from the start of the run). The same wait starts when you arm it.

If the trap misses, see [Troubleshooting](../reference/troubleshooting.md).
