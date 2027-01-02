---
title: Quick Start Guide
---

Read the [Safety Guidelines](safety.md) first. They tell you which vacuum you can use.

These steps are for the standard build. [Choose Your Options](options.md) shows what changes for the other builds.

## 1. Order the parts

Order the parts in the [Bill of Materials](../hardware/bom.md). They cost about $68. You need one order of M5Stack parts, plus the power cord. [Component Sourcing](../hardware/sourcing.md) has links to the shops.

## 2. Print

Use PETG or ASA and the [print settings](https://github.com/bandwith/ShopVacRatTrap/blob/main/3d_models/README.md#print-settings).

1. Print the [fit test](https://github.com/bandwith/ShopVacRatTrap/blob/main/3d_models/README.md#fit-test).
2. Print one `vacuum_adapter_universal.stl` and one `trap_body_front.stl`. Make sure that the socket and the sensors fit.
3. Print one `trap_ramp_entrance.stl`, one `trap_entrance_tube.stl`, one `bait_station.stl`, and one `bait_cap.stl`.
4. Print twelve `joint_clip.stl` and four `unit_strap.stl`, plus a few spares.

The files are in [`3d_models/`](https://github.com/bandwith/ShopVacRatTrap/tree/main/3d_models).

## 3. Load the firmware

Take the Atom Lite off the socket. Then follow the [Installation Guide](../software/installation.md).

If this is new to you, do [Your First Detection](first-detection.md) instead. That tutorial includes this step and shows you how the sensors work.

## 4. Assemble the trap

Follow the [Assembly Guide](../hardware/assembly.md).

## 5. Test

Follow the [Testing Guide](../software/testing.md). Test with a lamp first, and then with the vacuum.

If you use Home Assistant, [connect the trap](../software/home-assistant.md) after the tests.
