# Safety Guidelines

You do not wire any mains. The hazards below remain.

!!! danger "Never open the Atom Socket"
    It contains lethal voltage. If it is damaged, replace it.

<a id="vacuum"></a>
## Which vacuum you can use

- **120V, and 8A or less on the label.** M5Stack recommends at most 1000W for the socket. Many large shop vacuums draw 10-12A: **do not use them**.
- **A two-prong, double-insulated plug**, unless you have checked the ground. M5Stack's schematic does not show the outlet's ground hole connected. For a three-prong vacuum, unplug everything and use a multimeter to confirm that the ground hole connects to the middle pin of the power inlet. Never use an adapter or cut off the ground pin.
- **A hose 2.5 or 3 inches wide inside.** The adapter fits these two, and a rat gets stuck in a smaller one. In a 2.5 inch hose the adapter's opening is 57mm wide. Nobody has tested yet whether a large rat fits through.

The socket has a Japanese PSE rating. We found no US (UL) listing and no motor rating for it. Its schematic names the relay: 932-5VDC-SL-AHG, sold as 16A. The [relay's datasheet](https://item.szlcsc.com/378511.html) gives that rating for plain loads such as heaters, not for motors. The schematic also shows no part that absorbs the sparks a motor makes when it switches off. They wear the contacts until the relay may stick on, so stay at 8A or less.

## Before you start

- Use a GFCI-protected outlet, indoors and dry.
- Do not use an extension cord.
- Take the Atom Lite off the socket before you connect it to a computer.

## Emergency stop

**Use the switch on the power cord.** It cuts the mains to everything, even if the controller has crashed or the relay has stuck. Keep it within reach and test it at setup and every three months.

The button on the Atom Lite also stops the vacuum, but only while the firmware runs and the relay works. It **cannot** stop a stuck relay.

**The socket has a button of its own. It does nothing in this trap**, so never use it to stop the vacuum.

After you switch the power back on, the trap is armed again if it was armed before. If you cut the power during a run, it comes back disarmed.

**Switch off and unplug the trap before you** reach into the tube, clear a jam, change the bait or touch the cables. It can fire at any time while it is armed, and a warm hand in front of the sensors sets it off.

## Other limits

- The firmware disarms the trap when the vacuum draws more than 1000W for 2 seconds. This is a backup, not a circuit breaker.
- If the relay sticks on, the firmware reports a fault but cannot stop the vacuum. Use the cord switch and replace the socket.
- Nobody has certified the finished trap.
- Keep children and pets away from it, and label it.
- Wear gloves and a mask when you empty the vacuum. Rodents carry disease.
- Check your local rules on trapping animals.

## If something goes wrong

- **Shock:** cut the power before touching the person, then call emergency services.
- **Smoke or fire:** switch off or unplug if it is safe, use a Class C extinguisher, never water, and call the fire department.
