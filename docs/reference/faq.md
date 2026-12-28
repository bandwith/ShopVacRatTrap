# FAQ - Frequently Asked Questions

Common questions about the ShopVac Rat Trap project.

## General Questions

### What is this project?

The ShopVac Rat Trap is an open-source, ESP32-based IoT rodent control system that uses a shop vacuum for humane capture. It has three sensors, one power cord and Home Assistant integration.

### Is this safe?

You do not touch mains wiring: the vacuum plugs into a ready-made switched outlet. A switch on the power cord cuts everything. The finished trap is a hobby design and has no safety certification. Read the [Safety Guidelines](../getting-started/safety.md).

### How much does it cost?

About $63 in parts, before shipping and filament.

Plus a shop vacuum if you don't already have one (~$50-150).

### Do I need soldering skills?

No. Every part plugs in or clicks in.

### What programming experience do I need?

Minimal. ESPHome uses YAML configuration files, which are mostly fill-in-the-blank. If you can edit a text file, you can configure this project.

## Technical Questions

### Why ESP32 instead of Arduino or Raspberry Pi?

**ESP32 advantages:**
- Built-in WiFi
- Powerful enough for sensor processing
- Low power consumption
- ESPHome provides easy configuration
- Cheaper than Raspberry Pi
- More capable than basic Arduino

### Can this work without WiFi/Home Assistant?

Yes! The detection logic runs entirely offline on the ESP32. WiFi and Home Assistant are optional for:
- Notifications
- Remote monitoring
- Statistics tracking
- OTA updates

### What's the detection range?

- **Distance (VL53L0X)**: 10-80mm, across the tube
- **Body heat (STHS34PF80)**: near the sensor window
- **Vibration (BMI270)**: anything that shakes the front body

The trap entrance dimensions determine the effective detection zone.

### How accurate is the detection?

It has not been measured yet. All three sensors must agree before the vacuum runs, which favors missing a rodent over a false trigger.

### Can it detect small vs large rodents?

Not yet known. Small, light animals may not shake the tube enough. Lower the vibration threshold if the trap misses them.

### Can I get pictures of the rodents?

Yes, with the [optional camera](../hardware/camera.md), about $25.

### What shop vacuum should I use?

A **120V vacuum with 8A or less on the label**, a two-prong plug and a switch that stays on. Many large shop vacuums draw 10-12A and must not be used. See [which vacuum you can use](../getting-started/safety.md#vacuum).

## Component Questions

### Can I use different sensors?

The software is designed for the specific sensors listed, but you could adapt:
- Different ToF sensors (VL53L1X)
- Additional sensor types

This requires ESPHome configuration changes.

### Where do I buy components?

See [Component Sourcing](../hardware/sourcing.md) for:
- Direct vendor links
- Part numbers
- Alternative sources
- Auto-generated purchase files

### Can I use generic/cheaper parts?

**Atom Socket and power cord**: Use the listed parts, or a UL-listed cord with a switch. Never replace the socket with a bare relay

**Sensors**: Other boards with the same chips work, but may not fit the printed clips

**3D printed parts**: Must use PETG/ASA for durability

### What if a component is out of stock?

See the [substitutes](../hardware/sourcing.md#possible-substitutes). M5Stack parts are also sold by Mouser, DigiKey and others.

## Assembly Questions

### How long does assembly take?

Not measured yet. Printing takes longest. There are four sensor plugs, one long cable and 16 bolts.

### Do I need special tools?

No, only access to a 3D printer. The bolts take wing nuts.

### Can I assemble this without an electrician?

Yes. All mains connections are ordinary plugs. If your outlet is not grounded or GFCI-protected, have an electrician fix that first.

### Does it work on 230V?

No. This version of the Atom Socket is for 100-120V.

## Operation Questions

### How often should I empty it?

Within a day of each catch, before it smells. Then set **Capture Count** back to 0. Home Assistant can [remind you every morning](../software/home-assistant.md#empty-the-canister). The trap cannot smell or see what is in the canister.

### What happens when it's full?

The vacuum will still operate but may:
- Lose suction effectiveness
- Sound different (muffled)
- Draw a different amount of power (see **Vacuum Power**)

Set up HA automation to alert at specific capture counts.

### Can I use bait?

Yes! The design includes a removable bait station. Recommended baits:
- Peanut butter
- Cheese
- Chocolate
- Commercial rodent attractant

### Is it humane?

This depends on your definition and local regulations:
- **Capture**: Instantaneous via vacuum suction
- **Containment**: Rodent is contained in vacuum bag/canister
- **Disposal**: User's responsibility to handle humanely per local laws

Some jurisdictions require immediate euthanasia, others allow relocation.

### Can multiple traps work together?

Yes! Each trap is an independent ESPHome device. You can:
- Run multiple traps on the same HA instance
- Create coordinated automations
- Track statistics across devices
- Set up multi-zone coverage

## Troubleshooting Questions

### It's not triggering on rodents

Check:
1. System armed (`switch.rat_trap_system_armed`)
2. Detection thresholds not too strict
3. Sensors aligned properly
4. Recent trigger (cooldown period)

See [Troubleshooting Guide](troubleshooting.md#no-detection-false-negatives)

### Too many false triggers

Adjust thresholds in Home Assistant:
- Lower the far bound
- Raise the vibration threshold
- Lengthen the cooldown period

See [Troubleshooting Guide](troubleshooting.md#false-positives)

### WiFi keeps disconnecting

Common causes:
- Weak signal (add extender)
- Router compatibility (try different security)
- The metal vacuum or canister standing between the trap and the router

## Customization Questions

### Can I change the vacuum duration?

Yes, adjust in Home Assistant:
```
number.rat_trap_vacuum_runtime: 1-30 seconds
```

Default is 8 seconds.

### Can I disable certain sensors?

Yes, but every use of the sensor has to go, not only its definition. For example, for the distance sensor: remove it from `sensors.yaml`, drop its signal from `is_rodent_detected` in `detection_logic.h` and from the call in `sensors.yaml`, and remove it from **Tube Occupied** and **Run Diagnostics**. `esphome config` names any use you missed. Fewer signals mean more false triggers.

### Can I add more sensors?

Yes, any Grove I2C unit with an address other than 0x29, 0x5A or 0x68. All three hub outputs are in use, so add a second hub.

## Safety Questions

### Is there any dangerous voltage?

Yes, inside the Atom Socket and the vacuum. Never open the socket. The Grove cables carry 5V.

### What if I get shocked?

**Prevention** is key:
- Always disconnect power before work
- Never open the socket

**If shocked**:
- Call emergency services immediately
- Do not touch victim if still connected
- Begin CPR if trained

### Can children use this?

**No.** This is safety-critical equipment:
- Should be installed by adults
- Kept away from children
- Supervised operation only
- Clear labeling of hazards

## Legal Questions

### Are there patents on vacuum traps?

Possibly. The commercial Rat Vac likely has patent protection. This project is:
- **Educational/experimental** use only
- **Not for commercial sale**
- **Builder's responsibility** to check local patent law

When in doubt, consult a patent attorney.

### Is a permit required?

Depends on location. Check with your local authority for:
- Electrical permits (permanent AC installation)
- Building permits (structural modifications)
- Pest control regulations
- Wildlife handling permits

### Insurance implications?

Check with your insurance provider about:
- DIY electrical work coverage
- Liability for captured animals
- Property modifications
- Fire/safety device requirements

## Contributing Questions

### How can I contribute?

Many ways to help:
- Report bugs or issues
- Suggest improvements
- Submit code/hardware improvements
- Improve documentation
- Share your build photos/experience

See [Contributing Guide](../contributing/index.md)

### I found a bug, what do I do?

[:material-github: Open an Issue](https://github.com/bandwith/ShopVacRatTrap/issues/new)

Include:
- Description of bug
- Steps to reproduce
- Expected vs actual behavior
- Logs if applicable

### Can I sell kits/assembled units?

**No**, due to:
- Potential patent issues
- Liability concerns
- Safety certification requirements
- Open source license restrictions

You can share your personal build and help others build their own.

---

**Don't see your question?** Ask in [GitHub Discussions](https://github.com/bandwith/ShopVacRatTrap/discussions)!
