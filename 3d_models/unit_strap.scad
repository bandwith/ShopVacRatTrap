// ShopVac Rat Trap - Unit Strap
// Snaps over a sensor, the hub or the display and hooks into both sides of its pad. Four hold
// all electronics. Prints lying on its side, so the layers run along the arms.

include <trap_modules.scad>

module unit_strap_profile() {
    inside = unit_pad_half + 0.2;
    front = unit_thickness + 0.2;
    hook_x = strap_groove_x - 0.2;
    offset(r=-0.8) offset(delta=0.8) {          // Rounds the inner corners
        translate([front, -inside - strap_arm - 2.5])   // 2.5mm ears to pull on
            square([2.4, 2*(inside + strap_arm + 2.5)]);
        for (m = [0, 1])
            mirror([0, m])
                polygon([[front + 1, inside], [hook_x, inside], [hook_x - strap_hook, inside - strap_hook],
                         [hook_x - strap_hook - 0.5, inside - strap_hook], [hook_x - 2*strap_hook - 0.7, inside],
                         [hook_x - 2*strap_hook - 0.7, inside + strap_arm], [front + 1, inside + strap_arm]]);
    }
}

// The first two layers are smaller, so that they can squash without jamming
module unit_strap() {
    linear_extrude(height=0.41)
        offset(delta=-0.4) unit_strap_profile();
    translate([0, 0, 0.4])
        linear_extrude(height=strap_width - 0.4)
            unit_strap_profile();
}

// ========== RENDER ==========
unit_strap();
