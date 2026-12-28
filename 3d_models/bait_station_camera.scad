// ShopVac Rat Trap - Bait Station with Camera (optional)
// Print this instead of bait_station to add the camera. Same joints, port and cap,
// 45mm longer. The camera (above) and its light (below) clip in at -X and look
// across the tube at the bait port. Their hub clips in at +X, below the port.

include <trap_modules.scad>

// ========== CORE PARAMETERS ==========

bait_length = 125;                  // Tube body length
cradle_width = 70;                  // Cradle base width (clears 45-deg flange bolts)
port_z = 105;                       // Leaves room for the hub and its plug below

// Unit CamS3-5MP and RGB Unit, from M5Stack's drawings
camera_length = 40;                 // Case length (mm)
camera_lens_z = 13.5;               // Lens from the end opposite the cable socket (mm)
camera_window = 22.6;               // Clears the 3mm high lens bump, smaller than the case
light_eye_z = 12;                   // Row of three LEDs, from the end with the OUT socket (mm)

// ========== MODULES ==========

module camera_window_cuts() {
    depth = unit_face_x - tube_id/2 + 2;

    // Teardrop opening, prints without support
    translate([tube_id/2 - 2, 0, unit_low_z[1] + camera_lens_z])
        rotate([0, 90, 0])
            linear_extrude(height=depth + 0.1)
                hull() {
                    circle(d=camera_window);
                    translate([-camera_window/2 * 1.35, 0]) circle(r=0.5);
                }

    // The cable socket stands 1mm proud on the lens side; also clears its plug
    socket_z = unit_low_z[1] + camera_length - 9;
    translate([0, 6.8, 0])
        rotate([90, 0, 0])
            linear_extrude(height=13.6)
                polygon([[unit_face_x - 1.5, socket_z], [unit_face_x + 0.1, socket_z],
                         [unit_face_x + 0.1, socket_z + 23], [unit_face_x - 1.5, socket_z + 21.4]]);

    // One window per LED, sloping up toward the camera's view
    for (y = [-8, 0, 8])
        translate([0, y, unit_low_z[0] + light_eye_z])
            hull() {
                translate([unit_face_x, 0, 0])
                    rotate([0, 90, 0]) cylinder(d=6, h=0.1);
                for (dz = [0, 7])
                    translate([tube_id/2 - 4, 0, dz])
                        rotate([0, 90, 0]) cylinder(d=6, h=0.1);
            }
}

module bait_station_camera() {
    difference() {
        union() {
            trap_module_base(bait_length, male_end=true, female_end=true);
            tube_cradle_base(bait_length, cradle_width=cradle_width);
            bayonet_bait_port_boss(port_z);
            unit_mounts(bait_length, [[180, unit_low_z[0], unit_length],
                                      [180, unit_low_z[1], camera_length],
                                      [0, unit_low_z[0], unit_length]]);
        }
        bayonet_bait_port_cuts(port_z);
        rotate([0, 0, 180])
            camera_window_cuts();
    }
}

// ========== RENDER ==========
bait_station_camera();
