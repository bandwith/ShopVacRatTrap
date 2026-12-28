# Component Dimensions

The printed parts rely on these sizes. They are set in `3d_models/trap_modules.scad`; the cradle's clearance is in `vacuum_adapter_universal.scad`. `tests/test_3d_models.py` checks that the socket and unit case sizes here match the models.

| Part | Size | Printed feature |
|------|------|-----------------|
| Atom Socket (K055) | 89.4 × 41.4 × 32 mm, plus outlets, handle and a 1.3mm inlet rim | Cradle on `vacuum_adapter_universal`, 0.4mm clearance on each side and 0.4mm in depth |
| ToF, TMOS PIR and Hub units | 32 × 24 × 8 mm | Clips on `trap_body_front`, 0.3mm clearance per side |
| 6-DoF unit | 24 × 24 × 8 mm | Same clips, shorter |
| Camera (Unit CamS3-5MP), optional | 40 × 24 × 8 mm, plus a 3mm lens bump | Same clips on `bait_station_camera`, longer |
| Grove (HY2.0-4P) plug | about 10 × 5.5 mm | Cable channel, 11.5 × 7 mm |
| Tube | 101.6mm outside, 95.2mm inside | 4 inch PVC size |

The socket sizes are from M5Stack's [drawing](https://docs.m5stack.com/en/atom/atom_socket) and the unit sizes from their product pages. The camera and RGB Unit sizes are from their drawings. All units, with the positions of their sensors, lens and LEDs, were compared with M5Stack's [3D files](https://github.com/m5stack/M5_Hardware). The plug size is an estimate, so check it against your parts before printing.

## Chew resistance

- Tube and cable channel walls are 3.2mm, flanges 5mm.
- Each joint overlaps by 9.5mm, so no seam is exposed inside the tube.
- The cable runs in a channel outside the tube. It is open at both ends and at one 20mm slot on the side of the front body, where the cable goes in.
- The sensors and their short cables sit **outside** the tube without a cover.
