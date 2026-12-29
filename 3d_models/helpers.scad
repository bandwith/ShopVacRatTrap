// ShopVac Rat Trap - Helper Modules
// Reusable geometry primitives for trap components.
// This file must NOT render any geometry on its own.

// ========== TUBE ==========
// Generates a hollow cylinder (pipe section).
// Parameters:
//   length - axial length of tube
//   od     - outer diameter
//   wall   - wall thickness
module tube(length, od, wall) {
    difference() {
        cylinder(d=od, h=length);
        translate([0, 0, -1])
            cylinder(d=od - 2*wall, h=length + 2);
    }
}
