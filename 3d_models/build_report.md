# STL Build Report

| Part | Qty | SCAD File | STL File | Description |
|------|-----|-----------|----------|-------------|
| bait_cap | 1 | bait_cap.scad | bait_cap.stl | Twist-lock bait cap with 3-tab bayonet lock |
| bait_station | 1 | bait_station.scad | bait_station.stl | Removable baiting section with bayonet lock port |
| bait_station_camera | 1 | bait_station_camera.scad | bait_station_camera.stl | Optional: replaces bait_station, adds a holder for the camera |
| fit_test | 2 | fit_test.scad | fit_test.stl | Small test piece for the joint and a sensor seat; not part of the trap |
| joint_clip | 12 | joint_clip.scad | joint_clip.stl | Snap clip that holds a tube joint together, three per joint |
| pipe_collar | 1 | pipe_collar.scad | pipe_collar.stl | Optional: joins a 2.5-inch PVC pipe to the trap, instead of trap_ramp_entrance and trap_entrance_tube |
| pipe_foot | 1 | pipe_foot.scad | pipe_foot.stl | Optional: holds up the open end of the PVC pipe |
| socket_test | 1 | socket_test.scad | socket_test.stl | Slice of the Atom Socket cradle to test the fit; not part of the trap |
| trap_body_front | 1 | trap_body_front.scad | trap_body_front.stl | Body tube section with seats for sensors, hub and display |
| trap_entrance_tube | 1 | trap_entrance_tube.scad | trap_entrance_tube.stl | Straight entrance section; a rat is inside before the sensors see it |
| trap_ramp_entrance | 1 | trap_ramp_entrance.scad | trap_ramp_entrance.stl | Entrance with a ramp; trap_entrance_tube continues it |
| unit_strap | 4 | unit_strap.scad | unit_strap.stl | Snap strap that holds a sensor, the hub or the display |
| vacuum_adapter_universal | 1 | vacuum_adapter_universal.scad | vacuum_adapter_universal.stl | Adapter for a 2.5-inch vacuum hose with Atom Socket cradle |

`tests/test_3d_models.py` checks that each part is one closed solid that stands on the print bed and needs no supports.
