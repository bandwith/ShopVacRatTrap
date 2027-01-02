---
title: Safety Guidelines
---

You do not connect any mains wires. The hazards on this page remain.

:::danger[Never open the Atom Socket]
It contains lethal voltage. If the socket is damaged, replace it.
:::

<a id="vacuum"></a>
## Which vacuum you can use

Use only a vacuum that meets all of these conditions:

- **The label shows 120V, and 8A or less.** M5Stack recommends a maximum of 1000W for the socket. Many large shop vacuums draw 10-12A. **Do not use them.**
- **The plug is safe for this socket.** Use a double-insulated vacuum with a two-prong plug. You can also use a three-prong vacuum, but only if the socket passes the ground test below.
- **The hose is 2.5 inches wide inside.** This size fits the adapter, and a rat gets stuck in a smaller hose. The opening of the adapter is 57mm wide. Nobody tested yet whether a large rat fits through it.

### Ground test for a three-prong plug

M5Stack's schematic does not show a connection to the ground hole of the outlet. Do this test before you use a three-prong vacuum:

1. Unplug everything.
2. Use a multimeter to measure between the ground hole of the outlet and the middle pin of the power inlet.
3. If they do not connect, do not use a three-prong vacuum.

Never use a plug adapter. Never cut off the ground pin.

### Why the limit is 8A

The socket has a Japanese PSE rating. We found no US (UL) listing and no motor rating for it.

The schematic names the relay: 932-5VDC-SL-AHG, sold as 16A. The [relay's datasheet](https://item.szlcsc.com/378511.html) gives that rating for simple loads such as heaters, not for motors.

A motor makes sparks at the relay contacts when it stops. The schematic shows no part that absorbs these sparks. The sparks wear the contacts, and a worn relay can stick in the on position. For this reason, stay at 8A or less.

## Before you start

- Use a GFCI-protected outlet in a dry, indoor place.
- Do not use an extension cord.
- Take the Atom Lite off the socket before you connect it to a computer.

## Emergency stop

**Turn off the switch on the power cord.** These guides call it the cord switch. It cuts the mains power to everything. It works even if the controller crashed or the relay is stuck.

Keep the cord switch within reach. Test it at setup and every three months.

The button on the Atom Lite also stops the vacuum, but only while the firmware runs and the relay works. The button **cannot** stop the vacuum if the relay is stuck.

**The socket has its own button. That button does nothing in this trap.** Never use it to stop the vacuum.

When you turn the power on again, the trap goes back to its last saved state, armed or disarmed. The trap needs up to one minute to save the armed state. If you cut the power during a run, the trap is disarmed when it starts again.

:::danger[Turn off the cord switch and unplug the trap before you touch it]
Do this before you reach into the tube, clear a jam, change the bait, or touch the cables. An armed trap can start the vacuum at any time. A warm hand in front of the sensors is enough.
:::

## Other limits

- The firmware disarms the trap when the vacuum draws more than 1000W for 2 seconds. This is a backup, not a circuit breaker.
- If the relay is stuck on, the firmware reports a fault but cannot stop the vacuum. Turn off the cord switch and replace the socket.
- The finished trap has no safety certification.
- Keep children and pets away from the trap. Put a warning label on it.
- Wear gloves and a mask when you empty the vacuum. Rodents carry disease.
- Read your local rules on trapping animals.

## If something goes wrong

**Electric shock:**

1. Cut the power before you touch the person.
2. Call emergency services.

**Smoke or fire:**

1. Turn off the cord switch or unplug the trap, if this is safe.
2. Use a Class C extinguisher. Never use water.
3. Call the fire department.
