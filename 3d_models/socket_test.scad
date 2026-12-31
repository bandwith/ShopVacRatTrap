// ShopVac Rat Trap - Socket Test
// A 12mm slice of the Atom Socket's cradle. Slide the socket through it before you print the
// vacuum adapter.

include <trap_modules.scad>
use <vacuum_adapter_universal.scad>

module socket_test() {
    intersection() {
        translate([0, 0, -flange_thickness - 1])
            union() {
                socket_cradle();
                // The bracket plate that the socket's back rests on
                translate([-cradle_ground_offset, -cradle_ground_offset, 0])
                    cube([4, 69, 40]);
            }
        translate([-150, 11.1 - cradle_ground_offset, 0])
            cube([150, 47.8, 12]);
    }
}

// ========== RENDER ==========
socket_test();
