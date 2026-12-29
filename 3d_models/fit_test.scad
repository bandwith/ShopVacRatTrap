// ShopVac Rat Trap - Fit Test
// Print two of these, one joint_clip and one unit_strap before the large parts. The pieces have the real
// joint on both ends, so one plugs onto the other, and a real sensor seat on the inside.

include <trap_modules.scad>

module fit_test() {
    body = 30;
    width = 64;
    pad_x = 38;                         // Plane the sensor rests on
    unit_z = 13;
    lap = lip_length + inner_taper_h;   // The other piece's lip slides in up to here

    intersection() {
        rotate([0, 0, -joint_clip_angles[0]])
            union() {
                flange_joint_female(include_cable_conduit=false);
                translate([0, 0, lip_length + flange_thickness]) {
                    tube(length=body, od=tube_od, wall=wall_thickness);
                    translate([0, 0, body]) flange_joint_male(include_cable_conduit=false);
                }
            }
        translate([30, -width/2, -1])
            cube([flange_od, width, 100]);
    }

    // Sensor pad: free of the wall at the bottom, where the lip goes
    difference() {
        intersection() {
            translate([pad_x, -unit_pad_half, 0])
                cube([12, 2*unit_pad_half, unit_z + unit_length + 4.5]);
            union() {
                cylinder(d=tube_id - 1.6, h=100);
                translate([0, 0, lap + 0.5]) cylinder(d=tube_id + wall_thickness, h=100);
            }
        }
        translate([pad_x, 0, unit_z])
            rotate([0, 0, 180])
                strap_notches(unit_length);
    }
    translate([pad_x, 0, unit_z])
        rotate([0, 0, 180])
            unit_seat(unit_length);
}

// ========== RENDER ==========
fit_test();
