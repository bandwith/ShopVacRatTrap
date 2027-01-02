// ShopVac Rat Trap - Flat Ramp Entrance
// Wide, low-threshold entrance ramp that narrows into the trap tube, then a short straight neck.
// trap_entrance_tube continues it, so the sensors come so late that a large rat is completely
// inside when the vacuum starts. Connects to trap_entrance_tube via flange_joint_male at the top (+Z end).
// Oriented in printable perspective: wide entrance face flat on the build plate (z=0),
// rising vertically along +Z to the male flange joint at z=ramp_length
// so the entire ramp prints with zero supports and zero overhangs.

include <trap_modules.scad>

// ========== CORE PARAMETERS ==========

ramp_length = 112.5;                // With flange and lip 127mm, as tall as trap_entrance_tube (mm)
ramp_taper_length = 60;             // Length over which wide entrance transitions to tube
ramp_width = flange_od;             // Wide base at entrance (mm)
ramp_floor_thickness = 4;           // Floor panel thickness at entrance (mm)
side_wall_thickness = 4;            // Side wall thickness at entrance (mm)
side_wall_height_front = 40;        // Side wall vertical height at entrance before arch (mm)

// ========== MODULES ==========

module trap_ramp_entrance() {
    chamfer_h = (flange_od - tube_od) / 2; // Male flange support cone height
    neck_length = ramp_length - ramp_taper_length; // Straight tube below the male flange

    difference() {
        union() {
            // --- LOFT FROM WIDE FLAT-FLOOR ENTRANCE (z=0) TO CIRCULAR TUBE (z=ramp_taper_length) ---
            hull() {
                // Front entrance outer profile (z = 0..1mm, flat on build plate)
                union() {
                    translate([-ramp_width/2, -cradle_ground_offset, 0])
                        cube([ramp_width, side_wall_height_front, 1]);
                    cylinder(d=tube_od + 2*wall_thickness, h=1);
                }

                // Rear outer profile at end of ramp flare (z = ramp_taper_length - 1 .. ramp_taper_length)
                translate([0, 0, ramp_taper_length - 1])
                    cylinder(d=tube_od, h=1);
            }

            // --- STRAIGHT NECK UP TO MALE FLANGE; rests on the entrance and the flange ---
            translate([0, 0, ramp_taper_length])
                cylinder(d=tube_od, h=neck_length);

            // --- MALE FLANGE JOINT AT REAR (+Z end, mates with trap_entrance_tube) ---
            translate([0, 0, ramp_length])
                flange_joint_male(include_cable_conduit=false); // No cable runs through the entrance
        }

        // --- TAPERED RAMP INTERIOR PASSAGEWAY ---
        // From a wide flat floor (4mm above ground) up a gentle slope to the round bore.
        hull() {
            // Front entrance inner opening at z = -0.1..1mm
            translate([0, 0, -0.1])
                union() {
                    translate([-(ramp_width/2 - side_wall_thickness),
                               -cradle_ground_offset + ramp_floor_thickness, 0])
                        cube([ramp_width - 2*side_wall_thickness,
                              side_wall_height_front - ramp_floor_thickness, 0.2]);
                    cylinder(d=tube_id, h=0.2);
                }

            // Rear circular bore at z = ramp_taper_length
            translate([0, 0, ramp_taper_length])
                cylinder(d=tube_id, h=0.2);
        }

        // --- REAR CYLINDRICAL BORE THROUGH NECK, MALE FLANGE, & LIP ---
        translate([0, 0, ramp_taper_length - 0.1])
            cylinder(d=tube_id, h=neck_length + flange_thickness + lip_length + 2);
    }
}

// ========== RENDER ==========
trap_ramp_entrance();
