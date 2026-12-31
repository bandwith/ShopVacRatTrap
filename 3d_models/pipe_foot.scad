// ShopVac Rat Trap - Pipe Foot (optional)
// Slides over the open end of the pipe, holds it level and keeps it from rolling.
// See pipe_collar.scad.

include <trap_modules.scad>

module pipe_foot() {
    length = 20;
    difference() {
        union() {
            cylinder(d=pipe_socket_od, h=length);
            translate([-cradle_ground_offset, -cradle_ground_offset, 0])
                cube([2*cradle_ground_offset, 5, length]);
            translate([-20, -cradle_ground_offset, 0])
                cube([40, cradle_ground_offset, length]);
        }
        pipe_socket(length + 1);
    }
}

// ========== RENDER ==========
pipe_foot();
