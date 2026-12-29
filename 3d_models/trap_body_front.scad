// ShopVac Rat Trap - Trap Body
// Tube section (125mm) that holds everything electronic except the Atom Socket.
// Connects to ramp entrance via flange_joint_female at z=0 end,
// and to bait_station via flange_joint_male at top (+Z) end.
// The two M5Stack sensors and their hub clip in at +X and -X, no tools needed.
// The display clips in between hub and cable conduit, tilted up by 45 degrees.
// Includes full-length flat cradle base (-Y) and top cable conduit (+Y).

include <trap_modules.scad>

// ========== CORE PARAMETERS ==========

body_length = 125;                  // Tube section length (not including joints)
cradle_width = 70;                  // Cradle base width (clears 45-deg flange bolts)

display_angle = 135;                // Upper -X side: visible from above, on the socket's side
display_low_z = 34;                 // Leaves room for the wing nut below it

// ========== MODULES ==========

// Unlike the other pads this one stops short of the flanges: it is in line with a bolt
module display_mount() {
    base_x = tube_id/2 + 1;
    half_width = unit_width/2 + print_tolerance + unit_clip_wall;
    z0 = display_low_z - 18;                    // 45-deg start below the clip's ledges
    z1 = display_low_z + display_length + 2;
    rotate([0, 0, display_angle]) {
        translate([0, half_width, 0])
            rotate([90, 0, 0])
                linear_extrude(height=2*half_width)
                    polygon([[base_x, z0], [unit_face_x, z0 + unit_face_x - base_x],
                             [unit_face_x, z1], [base_x, z1]]);
        translate([unit_face_x, 0, display_low_z])
            unit_clip(display_length);
    }
}

module trap_body_front() {
    difference() {
        union() {
            // Main tube with female flange (z=0), male flange (top), and cable conduit
            trap_module_base(body_length, male_end=true, female_end=true);

            // Continuous flat cradle base from z=0 (build plate) to top flange
            tube_cradle_base(body_length, cradle_width=cradle_width);

            unit_mounts(body_length);
            display_mount();
        }

        unit_window_cuts();
        conduit_entry_cut(98);
    }
}

// ========== RENDER ==========
trap_body_front();
