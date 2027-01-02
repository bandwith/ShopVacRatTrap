---
title: Sensor Logic
---

The trap starts the vacuum by itself only when **both** signals agree:

| Signal | Sensor | When the signal is on |
|--------|--------|-----------------------|
| Distance | ToF Unit (VL53L0X) | Two readings in a row are below the far bound (default 50mm). The signal then stays on for 2 more seconds |
| Body heat | TMOS PIR Unit (STHS34PF80) | The sensor detects a warm body |

Both signals must be on together for 0.3 seconds.

**Manual Trigger** ignores the sensors and the cooldown. It starts the vacuum whenever the trap is armed.

This rule is **Rodent Detected** in `esphome/packages/rat-trap-base.yaml`. Nobody tested the rule with real rodents yet.

:::caution[A hand or a pet also starts the vacuum]
The sensors react to anything warm. Disarm the trap, turn off the cord switch, and unplug the trap before you reach in.
:::

## Why the sensors work this way

- A mouse walks through the narrow distance beam in a fraction of a second. For this reason, the distance signal stays on for 2 more seconds.
- The heat sensor is 55mm deeper in the tube and has a much wider view. It detects the mouse a little later and for a longer time.
- The first sensor is 263mm from the opening. Even a large rat is completely inside when the vacuum starts.
- Earlier versions also measured movement of the tube. A mouse is too light to shake these parts, so that version could not detect a mouse.

## Set the far bound

The far bound is the longest distance that counts as a rodent. The ToF sensor looks across the tube. In an empty tube, it measures the opposite wall, about 70mm away.

1. Make sure that the tube is empty.
2. Read **ToF Distance**.
3. Set **Detection Far Bound** about 20mm below that value. If the value is too high, the distance signal is always on.
4. Make sure that **Tube Occupied** is off.

## What happens during a run

1. **Start:** Both signals agree, the trap is armed, and the cooldown is over. The trap starts the vacuum.
2. **Run:** The vacuum runs for the set time (default 8 seconds).
3. **Power check:** If the power meter shows that the vacuum did not start, the trap reports a fault and disarms itself.
4. **Tube check:** The trap waits up to 10 seconds for a clear tube. If something is still in front of the sensors, or a sensor does not answer, the trap reports a fault. It then disarms itself, so that it does not start the vacuum again.
5. **Count:** If the tube is clear, **Capture Count** goes up by one.
6. **Cooldown:** The trap waits before it can react to the sensors again. The default is 30 seconds from the start of the run. The same wait starts when you arm the trap.

**Capture Count** stays the same if the power meter gave no answer for 5 seconds during the run. It also stays the same if a sensor gave no answer for more than one second.

If the trap restarts or loses power during the run, it reports a fault when it starts again. The trap is then disarmed.

If the trap does not detect a rodent, read [Troubleshooting](../reference/troubleshooting.md).
