// ShopVac Rat Trap - Entrance Tube
// Straight section between trap_ramp_entrance and trap_body_front. With it, the entrance is two
// parts of 127mm, so it fits a printer that stops at 230mm. No cable runs through it.
// Printed upright: female flange flat on the build plate (z=0), male flange at the top.

include <trap_modules.scad>

// With the ramp's 112.5mm, the joint to trap_body_front stays 235mm from the opening,
// so the first sensor stays 263mm from the opening
entrance_tube_length = 97.5;

module trap_entrance_tube() {
    body_z = lip_length + flange_thickness;

    difference() {
        union() {
            flange_joint_female(include_cable_conduit=false);
            translate([0, 0, body_z])
                cylinder(d=tube_od, h=entrance_tube_length);
            translate([0, 0, body_z + entrance_tube_length])
                flange_joint_male(include_cable_conduit=false);
            tube_cradle_base(entrance_tube_length);
        }
        translate([0, 0, body_z - 0.5])
            cylinder(d=tube_id, h=entrance_tube_length + flange_thickness + lip_length + 2);
    }
}

// ========== RENDER ==========
trap_entrance_tube();
