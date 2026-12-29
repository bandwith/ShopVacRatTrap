# STL Build Report

| Part | Qty | SCAD File | STL File | Description |
|------|-----|-----------|----------|-------------|
| bait_cap | 1 | bait_cap.scad | bait_cap.stl | Twist-lock bait cap with 3-tab bayonet lock |
| bait_station | 1 | bait_station.scad | bait_station.stl | Removable baiting section with bayonet lock port |
| bait_station_camera | 1 | bait_station_camera.scad | bait_station_camera.stl | Optional: replaces bait_station, adds mounts for a camera and its light |
| trap_body_front | 1 | trap_body_front.scad | trap_body_front.stl | Front body tube section with clip-in sensor mounts |
| trap_body_rear | 1 | trap_body_rear.scad | trap_body_rear.stl | Rear body tube section with vacuum chamber transition |
| trap_ramp_entrance | 1 | trap_ramp_entrance.scad | trap_ramp_entrance.stl | 4-inch horizontal entry ramp with anti-backout teeth |
| vacuum_adapter_universal | 1 | vacuum_adapter_universal.scad | vacuum_adapter_universal.stl | Universal stepped vacuum hose adapter with Atom Socket cradle |

`tests/test_3d_models.py` checks that each part is one closed solid that stands on the print bed and needs no supports.
