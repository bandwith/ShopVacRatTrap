# Component Dimensions

The printed parts rely on these sizes. They are set in `3d_models/trap_modules.scad`; the cradle's clearance is in `vacuum_adapter_universal.scad`. `tests/test_3d_models.py` checks that the socket and unit case sizes here match the models.

| Part | Size | Printed feature |
|------|------|-----------------|
| Atom Socket (K055) | 89.4 × 41.4 × 32 mm, plus outlets, handle and a 1.3mm inlet rim | Cradle on `vacuum_adapter_universal`, 0.4mm clearance on each side and 0.4mm in depth |
| ToF, TMOS PIR and Hub units | 32 × 24 × 8 mm | Seats on `trap_body_front`, 0.4mm clearance per side, held by `unit_strap` |
| OLED unit | 56 × 24 × 8 mm | Seat on `trap_body_front`, tilted up by 45 degrees, held by `unit_strap` |
| Camera board (DFR1154), optional | 42 × 42 × 1.6 mm, lens about 10mm high | Holder on `bait_station_camera`, 0.4mm clearance per side |
| Grove (HY2.0-4P) plug | about 10 × 5.5 mm | Cable channel, 11.5 × 7 mm |
| Tube | 63mm inside, 69.4mm outside | All tube parts, see [why](https://github.com/bandwith/ShopVacRatTrap/blob/main/3d_models/README.md#tube-width-and-length) |

The socket sizes are from M5Stack's [drawing](https://docs.m5stack.com/en/atom/atom_socket) and the unit sizes from their product pages. The camera board's outline is from DFRobot's [drawing](https://wiki.dfrobot.com/SKU_DFR1154_ESP32_S3_AI_CAM); its lens and lights were measured in DFRobot's pictures, so check them against your board before printing. The M5Stack units, with the positions of their sensors, were compared with M5Stack's [3D files](https://github.com/m5stack/M5_Hardware). The plug size is an estimate, so check it against your parts before printing.

## Chew resistance

- Tube and cable channel walls are 3.2mm, flanges 5mm.
- Each joint overlaps by 9.5mm, so no seam is exposed inside the tube.
- The cable runs in a channel outside the tube. It is open at both ends and at one 20mm slot on the side of the front body, where the cable goes in.
- The sensors and their short cables sit **outside** the tube without a cover.
