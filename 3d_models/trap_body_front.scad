// ShopVac Rat Trap - Trap Body
// Tube section (125mm) that holds everything electronic except the Atom Socket.
// Connects to ramp entrance via flange_joint_female at z=0 end,
// and to bait_station via flange_joint_male at top (+Z) end.
// The two M5Stack sensors and their hub sit at +X and -X, each held by a unit_strap.
// The display sits between hub and cable conduit, tilted up by 45 degrees.
// Includes full-length flat cradle base (-Y) and top cable conduit (+Y).

include <trap_modules.scad>

// ========== CORE PARAMETERS ==========

body_length = 125;                  // Tube section length (not including joints)

display_angle = 135;                // Upper -X side: visible from above, on the socket's side
display_low_z = 38;                 // Leaves room for the joint clips

// ========== MODULES ==========

// Unlike the other pads this one stops short of the flanges, clear of the joint clips
module display_mount() {
    base_x = tube_id/2 - 2;
    half_width = unit_pad_half;
    z0 = display_low_z - 11.6 - (unit_face_x - base_x); // 45-deg start below the seat's ledges
    z1 = display_low_z + display_length + 5;
    rotate([0, 0, display_angle]) {
        difference() {
            translate([0, half_width, 0])
                rotate([90, 0, 0])
                    linear_extrude(height=2*half_width)
                        polygon([[base_x, z0], [unit_face_x, z0 + unit_face_x - base_x],
                                 [unit_face_x, z1], [base_x, z1]]);
            translate([unit_face_x, 0, display_low_z])
                strap_notches(display_length);
        }
        translate([unit_face_x, 0, display_low_z])
            unit_seat(display_length);
    }
}

module trap_body_front() {
    difference() {
        union() {
            // Main tube with female flange (z=0), male flange (top), and cable conduit
            trap_module_base(body_length, male_end=true, female_end=true);

            // Continuous flat cradle base from z=0 (build plate) to top flange
            tube_cradle_base(body_length);

            unit_mounts(body_length);
            display_mount();
        }

        // Keep the bore free of the pads
        translate([0, 0, -1])
            cylinder(d=tube_id, h=body_length + 40);

        unit_window_cuts();
        conduit_entry_cut(98);
    }
}

// ========== RENDER ==========
trap_body_front();
