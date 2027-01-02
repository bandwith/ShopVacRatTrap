// ShopVac Rat Trap - Full Assembly Visualization
// Transforms the printable parts from their build-plate print orientations (z >= 0)
// into the horizontal assembled rat trap coordinate frame (Z >= 0 resting on ground).
// Uses 'use' to import module definitions without executing top-level renders.

$fn = 100;

include <trap_modules.scad>
use <trap_ramp_entrance.scad>
use <trap_entrance_tube.scad>
use <pipe_collar.scad>
use <pipe_foot.scad>
use <trap_body_front.scad>
use <bait_station.scad>
use <bait_station_camera.scad>
use <bait_cap.scad>
use <vacuum_adapter_universal.scad>
use <joint_clip.scad>
use <unit_strap.scad>

// ========== ASSEMBLY PARAMETERS ==========

with_camera = false;                // true = bait_station_camera instead of bait_station
with_pipe = false;                  // true = PVC pipe instead of trap_ramp_entrance

_joint_height = lip_length + flange_thickness;

// Section lengths (axial advance between flange mating faces along +X)
_ramp_length = 112.5;
_ramp_advance = _ramp_length + flange_thickness;                 // Joint 1
_entrance_tube_length = 97.5;
_entrance_tube_advance = _joint_height + _entrance_tube_length + flange_thickness; // Joint 2
_body_length = 125;
_body_advance = _joint_height + _body_length + flange_thickness; // Joint 3
_bait_length = 80;
_bait_advance = _joint_height + _bait_length + flange_thickness; // Joint 4

// Axial positions of the 5 inline tube sections along +X
_x_ramp = 0;
_x_entrance_tube = _ramp_advance;
_x_front = _x_entrance_tube + _entrance_tube_advance;
_x_bait = _x_front + _body_advance;
_x_adapter = _x_bait + _bait_advance;

// Bait port parameters matching bait_station.scad & trap_modules.scad
_bait_port_z = 55;                                      // Along the bait station
_bait_port_tip_r = tube_od / 2 + 15;                   // From the tube axis
_bait_slot_base_r = _bait_port_tip_r - 4.8;             // Lock slot base
_bait_cap_height = 10;
_bayonet_rotation = 30;

show_exploded = false;              // false = mated assembly, true = exploded view
show_components = true;             // Show electronic component placeholders
explode_distance = 40;              // Gap between parts in exploded view (mm)

// ========== COMPONENT PLACEHOLDER MODULES ==========

module atom_socket_placeholder() {
    // Outlet end at z=0, back at x=0, outlets toward -X
    color("orange") translate([-32, -20.7, 0]) cube([32, 41.4, 89.4]);
    color("dimgray") translate([-41.5, -12, 58]) cube([10, 24, 24]);
}

module unit_placeholder(length=32) {
    color("white") translate([0, -12, 0]) cube([8, 24, length]);
}

module display_placeholder() {
    unit_placeholder(56);
    color("black") translate([8, -8.2, 3.9]) cube([0.2, 16.4, 31.9]);
}

module camera_placeholder() {
    color("black") {
        translate([0, -21, 0]) cube([1.6, 42, 42]);                                  // Board
        translate([-10, 0, 14.9]) rotate([0, 90, 0]) cylinder(d=10.5, h=10);         // Lens
    }
    color("silver") translate([1.6, -11.2, 35]) cube([3.2, 9, 8]);                   // USB-C socket
}

// ========== PART PLACEMENT MODULES (in assembly frame) ==========
// All 5 tube sections use the exact same rigid rotation rotate([90, 0, 90]) from their
// upright build-plate orientation (z >= 0) into the horizontal +X trap axis (Z >= 0).

module placed_ramp_entrance(e=0) {
    translate([_x_ramp - 2 * e, 0, cradle_ground_offset])
        rotate([90, 0, 90])
            trap_ramp_entrance();
}

module placed_entrance_tube(e=0) {
    translate([_x_entrance_tube - e, 0, cradle_ground_offset])
        rotate([90, 0, 90])
            trap_entrance_tube();
}

_pipe_length = 228;                 // 9 inches
_collar_length = pipe_depth + (pipe_socket_d - tube_id)/2 + 0.5 + flange_thickness;
_x_pipe = _x_front - _collar_length + pipe_depth - _pipe_length;

module placed_pipe_collar(e=0) {
    translate([_x_front - _collar_length - e, 0, cradle_ground_offset])
        rotate([90, 0, 90])
            pipe_collar();
}

module placed_pipe_foot(e=0) {
    translate([_x_pipe - e, 0, cradle_ground_offset])
        rotate([90, 0, 90])
            pipe_foot();
}

module placed_body_front(e=0) {
    translate([_x_front, 0, cradle_ground_offset])
        rotate([90, 0, 90])
            trap_body_front();
}

module placed_bait_station(e=0) {
    translate([_x_bait + e, 0, cradle_ground_offset])
        rotate([90, 0, 90])
            bait_station_module();
}

module placed_bait_station_camera(e=0) {
    translate([_x_bait + e, 0, cradle_ground_offset])
        rotate([90, 0, 90])
            bait_station_camera();
}

module placed_bait_cap(e=0) {
    // Twist-locked onto bait_station's side-mounted (+Y_world) bayonet port.
    // Under rotate([90, 0, 0]), polar angle maps as theta_port = 180 - theta_cap;
    // rotating cap by 70 deg aligns the 55/175/295 deg tabs with the entry slots,
    // and subtracting _bayonet_rotation (30 deg -> 40 deg) seats them in the lock channels.
    cap_outer_y = _bait_slot_base_r + 0.2 + _bait_cap_height + e;
    translate([_x_bait + _bait_port_z + e, cap_outer_y, cradle_ground_offset])
        rotate([90, 0, 0])
            rotate([0, 0, 96 - _bayonet_rotation])
                bait_cap();
}

module placed_vacuum_adapter(e=0) {
    translate([_x_adapter + 2 * e, 0, cradle_ground_offset])
        rotate([90, 0, 90])
            vacuum_adapter_universal();
}

module placed_joint_clips(e=0) {
    joints = [if (!with_pipe) _x_entrance_tube - 1.5*e, _x_front - e/2, _x_bait + e/2, _x_adapter + 1.5*e];
    for (x = joints, a = joint_clip_angles)
        translate([x, 0, cradle_ground_offset])
            rotate([90, 0, 90])
                rotate([0, 0, a])
                    translate([e, 4.5, 0])
                        rotate([90, 0, 0])
                            joint_clip();
}

module placed_unit_straps() {
    // [side angle, lower end, case length] of each unit, as in the front body
    translate([_x_front, 0, cradle_ground_offset])
        rotate([90, 0, 90])
            for (u = [[0, 20, 32], [0, 75, 32], [180, 75, 32], [135, 38, 56]])
                rotate([0, 0, u[0]])
                    translate([unit_face_x, 0, u[1] + u[2] - strap_low])
                        unit_strap();
}

// ========== FULL ASSEMBLY ==========

module full_assembly() {
    e = show_exploded ? explode_distance : 0;

    // 1. Entrance Ramp
    color("tan", 0.85)
        if (with_pipe) {
            placed_pipe_collar(e);
            placed_pipe_foot(e);
        } else {
            placed_ramp_entrance(e);
            placed_entrance_tube(e);
        }

    // 2. Trap Body
    color("mediumseagreen", 0.75)
        placed_body_front(e);

    // 3. Modular Bait Station (between body and vacuum adapter)
    color("darkorange", 0.8)
        if (with_camera) placed_bait_station_camera(e);
        else placed_bait_station(e);

    // 4. Bayonet Bait Cap (twist-locked onto bait_station port)
    color("goldenrod", 0.9)
        placed_bait_cap(e);

    // 5. Universal Vacuum Adapter
    color("slategray", 0.85)
        placed_vacuum_adapter(e);

    // 6. Joint clips
    color("firebrick")
        placed_joint_clips(e);

    // 7. Straps over the sensors, hub and display
    color("firebrick")
        placed_unit_straps();

    // Bought parts
    if (show_components) {
        if (with_pipe)
            color("white", 0.6)
                translate([_x_pipe - e, 0, cradle_ground_offset])
                    rotate([0, 90, 0])
                        tube(length=_pipe_length, od=pipe_od, wall=5.2);
        translate([_x_adapter + 2 * e, 0, cradle_ground_offset])
            rotate([90, 0, 90])
                translate([-cradle_ground_offset, 35 - cradle_ground_offset, flange_thickness])
                    atom_socket_placeholder();
        translate([_x_front, 0, cradle_ground_offset])
            rotate([90, 0, 90])
                for (u = [[0, 20, 32], [0, 75, 32], [180, 75, 32]])
                    rotate([0, 0, u[0]])
                        translate([unit_face_x, 0, u[1]])
                            unit_placeholder(u[2]);
        translate([_x_front, 0, cradle_ground_offset])
            rotate([90, 0, 90])
                rotate([0, 0, 135])
                    translate([unit_face_x, 0, 38])
                        display_placeholder();
        if (with_camera)
            translate([_x_bait + e, 0, cradle_ground_offset])
                rotate([90, 0, 90])
                    rotate([0, 0, 180])
                        translate([tube_od/2 + 9.2, 0, 18])
                            camera_placeholder();
    }
}

full_assembly();
