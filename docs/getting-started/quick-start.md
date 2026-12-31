# Quick Start Guide

Read the [Safety Guidelines](safety.md) first. They tell you which vacuums fit. These steps are for the standard build; [Choose Your Options](options.md) shows what changes for the others.

## 1. Order the parts

Everything is in the [Bill of Materials](../hardware/bom.md), about $68: one order of M5Stack parts plus the power cord. [Component Sourcing](../hardware/sourcing.md) links to the shops.

## 2. Print

Use PETG or ASA and the [print settings](https://github.com/bandwith/ShopVacRatTrap/blob/main/3d_models/README.md#print-settings), and print the fit test first. Then print one each of:

- `vacuum_adapter_universal.stl` and `trap_body_front.stl`: print these first, to check that the socket and sensors click in
- `trap_ramp_entrance.stl`
- `bait_station.stl` and `bait_cap.stl`

The files are in [`3d_models/`](https://github.com/bandwith/ShopVacRatTrap/tree/main/3d_models).

## 3. Load the firmware

Do this with the Atom Lite off the socket. Follow the [Installation Guide](../software/installation.md).

New to this? Do [Your First Detection](first-detection.md) instead. It includes this step and shows you how the sensors work.

## 4. Put it together

Follow the [Assembly Guide](../hardware/assembly.md).

## 5. Test

Work through the [Testing Guide](../software/testing.md), first with a lamp and then with the vacuum. Then add the trap to [Home Assistant](../software/home-assistant.md) if you use it.
