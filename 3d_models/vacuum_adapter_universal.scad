// ShopVac Rat Trap - Universal Vacuum Adapter
// Connects the trap tube to a 2.5" shop vac hose and holds the Atom Socket.
// Oriented in printable perspective: female flange flat on build plate (z=0),
// hose grip at the top (+Z).
// Uses the same assembly transform (rotate([90, 0, 90])) as all other tube sections:
//   +z_local -> +X_world (along trap axis)
//   +x_local -> +Y_world (side of trap; Atom Socket cradle on the -X side)
//   +y_local -> +Z_world (vertical; the bracket stands on the ground)

include <trap_modules.scad>

// ========== CORE PARAMETERS ==========

adapter_wall = 3;                   // Adapter body wall thickness (mm)

hose_id = 63.5;                     // 2.5" hose. A rat does not fit through smaller ones (mm)
grip_od = hose_id - 2*print_tolerance; // Goes into the hose (mm)
bore_id = grip_od - 2*adapter_wall;
grip_length = 30;                   // (mm)
taper_length = 14;                  // From the tube to the grip (mm)

// Atom Socket cradle on the -X side. The socket slides in along -Z, outlets facing
// outward (-Y_world) and power inlet up (+Z), until the latch clicks over its end.
bracket_face_x = -cradle_ground_offset; // The socket's back rests here
bracket_thickness = 4;              // Bracket plate thickness along X (mm)
bracket_height_y = 69;              // From the ground up (mm)
bracket_length_z = 80;              // z_local = 0..80mm
gusset_thickness = 5;               // Gusset rib thickness in Y_local (mm)

cradle_y = 35 - cradle_ground_offset; // Socket centreline, 35mm above the ground (mm)
cradle_clearance = 0.4;             // Around the socket (mm)
cradle_wall = 3;                    // Side wall and front lip thickness (mm)
cradle_lip = 3;                     // Lip reach over the socket's front edges (mm)
cradle_top_z = flange_thickness + socket_handle_z - 3; // Lips stop short of the handle
latch_width = 12;
latch_thickness = 2.5;
latch_hook = 1.8;                   // Must stay under the inlet's rim, 2.8mm from the back
latch_root_z = 50;                  // Longer finger = softer click

// ========== MODULES ==========

module socket_cradle() {
    inner_w = socket_width + 2*cradle_clearance;
    inner_d = socket_depth + cradle_clearance;
    outer_w = inner_w + 2*cradle_wall;

    translate([bracket_face_x, cradle_y, 0]) {
        difference() {
            // Floor, side walls and front lips, all standing on the build plate
            translate([-inner_d - cradle_wall, -outer_w/2, 0])
                cube([inner_d + cradle_wall + 1, outer_w, cradle_top_z]);
            translate([-inner_d, -inner_w/2, flange_thickness])
                cube([inner_d + 0.5, inner_w, cradle_top_z]); // Into the plate, which alone forms the back
            translate([-inner_d - cradle_wall - 1, -inner_w/2 + cradle_lip, flange_thickness])
                cube([cradle_wall + 2, inner_w - 2*cradle_lip, cradle_top_z]);
        }
    }
}

// Springy finger in line with the bracket plate; its hook holds the inlet end.
module socket_latch() {
    hook_z = flange_thickness + socket_length + cradle_clearance;
    x0 = bracket_face_x;
    translate([0, cradle_y + latch_width/2, 0])
        rotate([90, 0, 0])
            linear_extrude(height=latch_width)
                // Starts inside the plate: flush faces leave zero-area triangles in the STL
                polygon([[x0, latch_root_z + 1], [x0 + 0.5, latch_root_z - 1], [x0 + latch_thickness, latch_root_z - 1],
                         [x0 + latch_thickness, hook_z + 5], [x0, hook_z + 5],
                         [x0 - latch_hook, hook_z + 1.5], [x0 - latch_hook, hook_z], [x0, hook_z]]);
}

module vacuum_adapter_universal() {
    joint_height = lip_length + flange_thickness; // 15mm
    grip_z = bracket_length_z;                    // The hose starts above the bracket
    taper_z = grip_z - taper_length;

    difference() {
        union() {
            // --- FEMALE FLANGE JOINT at z=0 (rests flat on build plate) ---
            flange_joint_female(include_cable_conduit=true);

            // --- COLLAR, TAPER AND HOSE GRIP ---
            translate([0, 0, joint_height])
                cylinder(d=tube_od, h=taper_z - joint_height);
            translate([0, 0, taper_z])
                cylinder(d1=tube_od, d2=grip_od, h=taper_length);
            translate([0, 0, grip_z])
                cylinder(d=grip_od, h=grip_length);

            // Beveled friction rib near the top (45-deg slopes, zero overhang)
            translate([0, 0, grip_z + grip_length - 5]) {
                rib_od = (grip_od + hose_id) / 2;
                cylinder(d1=grip_od, d2=rib_od, h=1);
                translate([0, 0, 1]) cylinder(d=rib_od, h=1.5);
                translate([0, 0, 2.5]) cylinder(d1=rib_od, d2=grip_od, h=1);
            }

            // --- SOCKET BRACKET PLATE (-X side) ---
            translate([bracket_face_x, -cradle_ground_offset, 0])
                cube([bracket_thickness, bracket_height_y, bracket_length_z]);

            // Base flange tie-in plate at z = 0..flange_thickness (fuses bracket to flange on bed)
            hull() {
                translate([bracket_face_x, -cradle_ground_offset, 0])
                    cube([bracket_thickness, bracket_height_y, flange_thickness]);
                translate([-tube_id/2 + 5, -cradle_ground_offset, 0])
                    cube([4, bracket_height_y, flange_thickness]);
            }

            // Dual full-height gussets from the plate to the adapter wall, clear of the latch
            for (gy = [cradle_y + 8, cradle_y + 29]) {
                hull() {
                    translate([bracket_face_x, gy, 0])
                        cube([bracket_thickness, gusset_thickness, bracket_length_z]);
                    translate([-22, gy, 0])
                        cube([4, gusset_thickness, bracket_length_z]);
                }
            }
        }

        // --- FEMALE SOCKET POCKET & TRANSITION ---
        female_pocket();

        // --- BORE: tube, taper, hose grip ---
        translate([0, 0, inner_taper_h + lip_length - 0.1])
            cylinder(d=tube_id, h=taper_z - (inner_taper_h + lip_length) + 0.15);
        translate([0, 0, taper_z])
            cylinder(d1=tube_id, d2=bore_id, h=taper_length + 0.05);
        translate([0, 0, grip_z])
            cylinder(d=bore_id, h=grip_length + 1);

        // --- ROOM FOR THE LATCH (slots beside it, flex gap behind it) ---
        translate([bracket_face_x - 1, cradle_y - latch_width/2 - 1.5, latch_root_z])
            cube([bracket_thickness + 2, latch_width + 3, bracket_length_z]);
    }

    socket_cradle();
    socket_latch();
}

// ========== RENDER ==========
vacuum_adapter_universal();
