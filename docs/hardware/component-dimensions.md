---
title: Component Dimensions
---

The printed parts fit these sizes. `3d_models/trap_modules.scad` contains the sizes. `vacuum_adapter_universal.scad` contains the clearance of the cradle. The tests in `tests/test_3d_models.py` compare the case sizes of the socket and the units with the models.

| Part | Size | Printed feature |
|------|------|-----------------|
| Atom Socket (K055) | 89.4 × 41.4 × 32 mm, plus outlets, handle and a 1.3mm inlet rim | Cradle on `vacuum_adapter_universal`, 0.4mm clearance on each side and 0.4mm in depth |
| ToF, TMOS PIR and Hub units | 32 × 24 × 8 mm | Seats on `trap_body_front`, 0.4mm clearance per side, held by `unit_strap` |
| OLED unit | 56 × 24 × 8 mm | Seat on `trap_body_front`, tilted up by 45 degrees, held by `unit_strap` |
| Camera board (DFR1154), optional | 42 × 42 × 1.6 mm, lens about 10mm high | Holder on `bait_station_camera`, 0.4mm clearance per side |
| Grove (HY2.0-4P) plug | about 10 × 5.5 mm | Cable channel, 11.5 × 7 mm |
| Tube | 63mm inside, 69.4mm outside | All tube parts, see [tube width and length](https://github.com/bandwith/ShopVacRatTrap/blob/main/3d_models/README.md#tube-width-and-length) |

## Where the sizes come from

- **Socket:** M5Stack's [drawing](https://docs.m5stack.com/en/atom/atom_socket).
- **M5Stack units:** their product pages. We compared the units and the positions of their sensors with M5Stack's [3D files](https://github.com/m5stack/M5_Hardware).
- **Camera board:** DFRobot's [drawing](https://wiki.dfrobot.com/SKU_DFR1154_ESP32_S3_AI_CAM) for the outline. We measured the lens and the lights in DFRobot's pictures. Compare them with your board before you print.
- **Grove plug:** an estimate. Compare it with your parts before you print.

## Chew resistance

- The walls of the tube and the cable channel are 3.2mm thick. The flanges are 5mm thick.
- The sections overlap by 9.5mm at each joint, so the inside of the tube has no exposed seam.
- The cable runs in a channel outside the tube. The channel is open at both ends. It also has one 20mm slot on the side of the front body, where the cable goes in.
- The sensors and their short cables are **outside** the tube and have no cover.
