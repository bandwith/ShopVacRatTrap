// ShopVac Rat Trap - Pipe Collar (optional)
// Print this and pipe_foot instead of trap_ramp_entrance to use a piece of 2-1/2" Schedule 40
// PVC pipe as the entrance. The pipe pushes in from below, the collar joins trap_body_front.

include <trap_modules.scad>

module pipe_collar() {
    taper_h = (pipe_socket_d - tube_id) / 2;    // 45 deg from the pipe socket to the bore
    flange_z = pipe_depth + taper_h + 0.5;

    difference() {
        union() {
            cylinder(d=pipe_socket_od, h=flange_z + 1);
            translate([0, 0, flange_z])
                flange_joint_male(include_cable_conduit=false); // Closes the end of the cable channel
        }
        pipe_socket(pipe_depth);
        translate([0, 0, pipe_depth])
            cylinder(d1=pipe_socket_d, d2=tube_id, h=taper_h);
        translate([0, 0, pipe_depth + 1])
            cylinder(d=tube_id, h=100);
    }
}

// ========== RENDER ==========
pipe_collar();
