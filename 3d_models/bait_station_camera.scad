// ShopVac Rat Trap - Bait Station with Camera (optional)
// Print this instead of bait_station to add the camera. Same length, joints, port
// and cap. The camera clips in at -X and looks across the tube at the bait port.

include <trap_modules.scad>
use <bait_station.scad>

// ========== CORE PARAMETERS ==========

// DFRobot DFR1154, a bare board. Outline from the V1.1 drawing, the rest measured
// in DFRobot's pictures. z counts from the edge opposite the USB-C socket.
board_size = 42;                    // Square (mm)
board_thickness = 1.6;              // (mm)
lens_z = 14.9;                      // Lens centre, in the middle of the width (mm)
led_y = 15.5;                       // Two lights on each side, from the middle (mm)
led_z = [11.2, 20.3];               // (mm)

board_low_z = 18;                   // Leaves room for the USB-C plug below the top flange
board_face_x = 60;                  // Plane the board rests on: a 12mm high lens stays out of the tube
pocket_depth = 4;                   // Room for the parts beside the lens (mm)
pocket_half_width = 18.6;           // Clears the pins of the screw terminal (mm)
arm_root_x = 50;                    // The clips bend from here

// ========== MODULES ==========

// One block for the board and, outside a thin gap, the roots of both clips
module board_pad() {
    socket_id = tube_od + 2*lip_clearance;
    arm_y = board_size/2 + print_tolerance;
    x = tube_id/2 - 4;
    h = board_low_z + board_size + 2;           // Ends just above the clips, so the plug has room
    difference() {
        rotate([0, 0, 180]) {
            translate([x, -arm_y - unit_clip_wall, 0])
                cube([arm_root_x - x, 2*(arm_y + unit_clip_wall), h]);
            translate([x, -arm_y + 0.5, 0])
                cube([board_face_x - x, 2*(arm_y - 0.5), h]);
        }
        // Keep the bore and the female socket clear
        translate([0, 0, -1])
            cylinder(d=tube_id, h=h + 2);
        translate([0, 0, -1])
            cylinder(d=socket_id, h=lip_length + 1.01);
        translate([0, 0, lip_length])
            cylinder(d1=socket_id, d2=tube_id, h=(socket_id - tube_id)/2 + 0.01);
    }
}

// x=0 is the pad, z=0 the lower edge of the board. Prints without support.
module board_clip() {
    side = board_size/2 + print_tolerance;
    outer_y = side + unit_clip_wall;
    front = board_thickness + 0.3;              // Just in front of the seated board
    outer_x = front + 1.9;
    hook_z = 34;                                // Above the terminal and button at the edges
    top_z = board_size + 1.2;
    root_x = arm_root_x - board_face_x;

    // Ledge with lip
    translate([0, side - 0.5, 0])
        rotate([90, 0, 0])
            linear_extrude(height=2*(side - 0.5))
                polygon([[-1, -outer_x - 2], [outer_x, -1], [outer_x, unit_lip],
                         [front, unit_lip], [front, -0.2], [-1, -0.2]]);

    for (m = [0, 1])
        mirror([0, m, 0]) {
            // Side clip, growing out of its root at 45 degrees
            translate([0, outer_y, 0])
                rotate([90, 0, 0])
                    linear_extrude(height=unit_clip_wall)
                        polygon([[root_x - 1, hook_z - outer_x + root_x - 1], [outer_x, hook_z],
                                 [outer_x, top_z], [root_x - 1, top_z]]);

            // Hook over the back of the board. Starts inside the clip: flush
            // faces leave zero-area triangles in the STL
            hull() {
                translate([front, side + 0.25, hook_z])
                    cube([outer_x - 0.1 - front, 0.25, 0.01]);
                translate([0, 0, hook_z + unit_clip_reach + 0.25])
                    linear_extrude(height=top_z - 0.2 - hook_z - unit_clip_reach - 0.25)
                        polygon([[front, side + 0.5], [front, side + 0.25], [front + 0.2, side - unit_clip_reach],
                                 [front + 0.5, side - unit_clip_reach], [outer_x - 0.1, side + 0.25],
                                 [outer_x - 0.1, side + 0.5]]);
            }

            // End stop against the board's rounded corner
            translate([0.3, 0, 0])
                rotate([90, 0, 90])
                    linear_extrude(height=front)
                        polygon([[side + 0.5, board_size - 1.8], [side + 0.2, board_size - 1.8],
                                 [side - unit_clip_reach, board_size - 0.6], [side - unit_clip_reach, top_z - 0.4],
                                 [side + 0.5, top_z - 0.4]]);
        }
}

// Upright slot with a 45-deg roof, from the tube into the pocket
module window(half_width, z0, z1) {
    translate([tube_id/2 - 8, 0, 0])
        rotate([90, 0, 90])
            linear_extrude(height=board_face_x - tube_id/2 + 8)
                polygon([[-half_width, z0], [half_width, z0], [half_width, z1],
                         [0, z1 + half_width], [-half_width, z1]]);
}

module board_cuts() {
    // Pocket, open at the USB-C end
    translate([board_face_x - pocket_depth, -pocket_half_width, 2])
        cube([pocket_depth + 0.1, 2*pocket_half_width, board_size]);

    window(8, lens_z - 8, lens_z + 5);
    for (y = [-led_y, led_y])
        translate([0, y, 0])
            window(3, led_z[0] - 3, led_z[1] + 3);
}

// Room for the joint clip at 165 deg. The 45-deg roof follows the underside of the ledge.
module joint_clip_notch() {
    roof_z = flange_thickness + joint_clip_arm_hose + 0.5;
    roof_x = 57.7;                              // The slope starts here
    intersection() {
        rotate([0, 0, joint_clip_angles[1]])
            joint_clip_cut(joint_cut_r, flange_od, flange_thickness, 2*flange_od);
        rotate([90, 0, 180])
            translate([0, 0, -flange_od/2])
                linear_extrude(height=flange_od)
                    polygon([[0, 0], [flange_od, 0], [flange_od, roof_z + flange_od - roof_x],
                             [roof_x, roof_z], [0, roof_z]]);
    }
}

module bait_station_camera() {
    difference() {
        union() {
            bait_station_module();
            board_pad();
            rotate([0, 0, 180])
                translate([board_face_x, 0, board_low_z]) board_clip();
        }
        rotate([0, 0, 180])
            translate([0, 0, board_low_z]) board_cuts();
        joint_clip_notch();
        joint_clip_cuts_female();               // Again, the pad covers them
    }
}

// ========== RENDER ==========
bait_station_camera();
