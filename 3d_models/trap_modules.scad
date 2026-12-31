// ShopVac Rat Trap - Shared Module Library
// Defines all shared parameters, BOM component dimensions, and reusable modules.
// This file is included by all part files via: include <trap_modules.scad>
// It must NOT contain any top-level geometry render calls.

$fn = 100;
include <helpers.scad>

// ============================================================
// CORE TUBE DIMENSIONS
// Change tube_id (63 to 78mm) and rebuild: everything else follows. A wider tube needs a
// much stronger vacuum, because the air slips past the rat.
// ============================================================
tube_id = 63;                       // Inner diameter (mm)
wall_thickness = 3.2;               // Tube wall thickness (mm)
tube_od = tube_id + 2*wall_thickness;

// ============================================================
// PRINT PARAMETERS
// ============================================================
print_tolerance = 0.4;              // Clearance for mating parts (mm), loose enough for a badly calibrated printer
first_layer_relief = 0.6;           // Bevel where a squashed first layer would narrow a fit (mm)

// ============================================================
// CABLE CHANNEL PARAMETERS
// ============================================================
// Rectangular bore, sized so a Grove (HY2.0-4P) plug passes through.
cable_channel_width = 11.5;         // Bore width (X, mm)
cable_channel_height = 7;           // Bore height (Y, mm)
cable_channel_wall = 3.2;           // Same as the tube wall, for chew resistance
cable_channel_y = tube_od/2 + 1.5 + cable_channel_height/2; // Bore centre

// ============================================================
// FLANGE JOINT PARAMETERS
// Male lip slides into female socket; three joint_clip parts push over both flanges.
// The angles clear the cable conduit, cradle base, sensor pads and Atom Socket cradle.
// ============================================================
flange_od = tube_od + 28.4;         // Outer diameter of flange ring (mm)
flange_thickness = 5;               // Thickness of each flange plate (mm)
lip_length = 10;                    // Length of male lip / female socket depth (mm)
lip_clearance = print_tolerance;    // Radial clearance on the lip and, again, on its socket
socket_id = tube_od + 2*lip_clearance;  // Bore of the female socket (mm)
inner_taper_h = (socket_id - tube_id) / 2; // 45-deg step from the socket to the bore (mm)
joint_clip_angles = [45, 135, 315]; // Around the tube axis (deg)
joint_clip_width = 9;               // Keeps the bridges in the cutouts under 10mm (mm)
joint_clip_arm = 4;                 // Thickness of the stiff arm on the male side (mm)
joint_clip_arm_hose = 5;            // Other arm: too thick for the male cutout, so the clip can't go in backwards (mm)
joint_clip_base_r = flange_od/2 + 4; // Inner face of the clip's back, from the tube axis (mm)
joint_cut_r = tube_od/2 + 5.7;      // Inner end of the cuts for the clip (mm)
joint_tongue = 1.7;                 // Thickness of the springy tongue (mm)
joint_tongue_s = 0.1;               // Gap between the tongue and the mating face (mm)
joint_hook = 0.9;                   // Height of the tongue's hook (mm)
joint_tongue_length = 8;            // From the clip's back to the ledge (mm)
joint_ledge_r = joint_clip_base_r - joint_tongue_length; // The hook sits inward of this ledge (mm)
joint_ledge_depth = 2;            // Depth of the female recess at the ledge (mm)
joint_sag = 0.4;                    // Room for a sagging bridge above the hook (mm)
joint_flex_depth = 1.1;             // Male recess: room for the tongue to bend (mm)

// Ground reference distance from tube centerline (matches flange outer radius)
cradle_ground_offset = flange_od / 2;
cradle_width = sqrt(2)*joint_cut_r - 10; // Flat base, clear of the lower joint clip

// ============================================================
// OPTIONAL PIPE ENTRANCE (pipe_collar and pipe_foot instead of trap_ramp_entrance)
// ============================================================
pipe_od = 73;                       // 2-1/2" Schedule 40 PVC; about as wide inside as a 63mm tube (mm)
pipe_depth = 30;                    // How far the pipe goes into the collar (mm)
pipe_socket_d = pipe_od + 2*print_tolerance; // (mm)
pipe_socket_od = pipe_socket_d + 2*wall_thickness; // Stays inside the joint clips (mm)

// ============================================================
// BAYONET BAIT PORT PARAMETERS (shared by trap_body_front, bait_station, bait_cap)
// ============================================================
bait_port_id = 36;                  // Inner bore of bait port (mm)
bait_port_od = 40;                  // Outer diameter of port neck (mm)
bait_port_neck_height = 15;         // How far neck extends beyond tube_od/2 (mm)
bait_cap_od = 46;                   // Cap outer diameter (mm)
bait_cap_height = 10;               // Total cap height (mm)
bayonet_tab_count = 3;              // Number of locking tabs
bayonet_entry_angle = 26;           // Angular width of vertical entry slot (deg)
bayonet_tab_angle = 20;             // Angular width of locking tab on cap (deg)
bayonet_tab_height = 2;             // Axial thickness of locking tab (mm)
bayonet_slot_depth = 6;             // Axial drop of L-slot ring (mm)
bayonet_rotation = 30;              // Degrees to twist for lock
gasket_groove_width = 2.5;          // Width of sealing groove (mm)
gasket_groove_depth = 1.5;          // Depth of sealing groove (mm)

// ============================================================
// BOM COMPONENT DIMENSIONS - M5Stack Units (ToF U010, TMOS PIR U185, Hub U006)
// ============================================================
// All share a 24mm wide, 8mm thick case.
unit_width = 24;                    // Case width (mm)
unit_length = 32;                   // Case length (mm)
unit_thickness = 8;                 // Case thickness (mm)
display_length = 56;                // OLED Unit: same width and thickness, but longer (mm)
unit_eye_z = 8;                     // Sensor eye from the end opposite the cable socket (mm)

// ============================================================
// BOM COMPONENT DIMENSIONS - Atom Socket (K055)
// ============================================================
// From M5Stack's K055 drawing. Length excludes the power inlet's 1.3mm rim.
socket_length = 89.4;               // Outlet end to inlet end (mm)
socket_width = 41.4;                // (mm)
socket_depth = 32;                  // Back to front face, without outlets and handle (mm)
socket_handle_z = 55.7;             // Outlet end to the near side of the handle (mm)

// ============================================================
// MODULES
// ============================================================

// ---------- CABLE CONDUIT PROFILE ----------
// External top cable conduit + bridge web for a given Z span.
module cable_conduit_outer(h) {
    w = cable_channel_width + 2*cable_channel_wall;
    top = cable_channel_y + cable_channel_height/2 + cable_channel_wall;
    translate([-w/2, tube_od/2 - 2, 0])
        cube([w, top - tube_od/2 + 2, h]);
}

// Matching bore, to subtract.
module cable_channel_bore(h) {
    translate([-cable_channel_width/2, cable_channel_y - cable_channel_height/2, 0])
        cube([cable_channel_width, cable_channel_height, h]);
}

// ---------- JOINT CLIP CUTS ----------
// Shared by both flanges: x = distance from the tube axis, z = 0 at the mating face,
// male section below it and female section above it.
module joint_clip_cut(from_r, to_r, z0, z1) {
    w = joint_clip_width + 2*print_tolerance;
    translate([from_r, -w/2, z0])
        cube([to_r - from_r, w, z1 - z0]);
}

module joint_clip_cuts_male() {
    for (a = joint_clip_angles)
        rotate([0, 0, a]) {
            // One flat bridge, held at both ends; 0.2mm higher because it sags
            joint_clip_cut(joint_cut_r, flange_od, -flange_thickness - joint_clip_arm - 0.5, -flange_thickness + 0.2);
            joint_clip_cut(joint_cut_r, flange_od, -joint_flex_depth, 1);
        }
}

module joint_clip_cuts_female() {
    for (a = joint_clip_angles)
        rotate([0, 0, a]) {
            joint_clip_cut(joint_cut_r, flange_od, -1, joint_ledge_depth);
            joint_clip_cut(joint_cut_r, joint_ledge_r, -1, joint_ledge_depth + joint_hook + joint_sag);
        }
}

// ---------- PIPE SOCKET ----------
// To subtract. Six thin ribs stay and are crushed by the pipe, so it holds without glue.
module pipe_socket(h) {
    rib = print_tolerance + 0.2;
    difference() {
        translate([0, 0, -1])
            cylinder(d=pipe_socket_d, h=h + 1);
        for (a = [30 : 60 : 330])
            rotate([0, 0, a])
                translate([pipe_socket_d/2, 0, -2])
                    linear_extrude(height=h + 3)
                        polygon([[-rib, 0], [1, -rib - 1], [1, rib + 1]]);
    }
    // Lead-in, also makes room for a squashed first layer
    translate([0, 0, -0.01])
        cylinder(d1=pipe_socket_d + 2*first_layer_relief, d2=pipe_socket_d - 2*rib - 0.2, h=2);
}

// ---------- FEMALE SOCKET POCKET ----------
// To subtract. Receives the male lip, then narrows to the bore at 45 degrees.
module female_pocket() {
    translate([0, 0, -1])
        cylinder(d=socket_id, h=lip_length + 1.01);
    translate([0, 0, lip_length])
        cylinder(d1=socket_id, d2=tube_id, h=inner_taper_h + 0.01);
    translate([0, 0, -0.01])
        cylinder(d1=socket_id + 2*first_layer_relief, d2=socket_id, h=first_layer_relief);
}

// ---------- FLANGE JOINT MALE ----------
// Attached at the top (+Z end) of a tube section (at z = body_z_offset + length).
// Includes:
//   - A 45-deg downward support chamfer tapering from tube_od to flange_od
//     so the top flange prints with zero overhang.
//   - Flange plate from z=0..flange_thickness (mating face at z=flange_thickness).
//   - Male insertion lip from z=flange_thickness..flange_thickness + lip_length - 0.5.
module flange_joint_male(include_cable_conduit=true) {
    lip_od = tube_od - 2*lip_clearance;      // Fits inside the female socket
    effective_lip_h = lip_length - 0.5;      // 9.5mm (0.5mm axial clearance so flanges clamp)
    chamfer_h = (flange_od - tube_od) / 2;   // 14.2mm 45-deg support taper below flange

    difference() {
        union() {
            // 45-degree support cone tapering out from tube wall to flange_od
            translate([0, 0, -chamfer_h])
                cylinder(d1=tube_od, d2=flange_od, h=chamfer_h + 0.01);

            // Flange plate (mating face is top surface at z = flange_thickness)
            cylinder(d=flange_od, h=flange_thickness);

            // Male lip extending above flange mating face with 45-deg lead-in bevel
            translate([0, 0, flange_thickness]) {
                cylinder(d=lip_od, h=effective_lip_h - 0.8);
                translate([0, 0, effective_lip_h - 0.8])
                    cylinder(d1=lip_od, d2=lip_od - 1.6, h=0.8);
            }
        }

        // Main tube inner bore
        translate([0, 0, -chamfer_h - 1])
            cylinder(d=tube_id, h=chamfer_h + flange_thickness + effective_lip_h + 2);

        translate([0, 0, flange_thickness])
            joint_clip_cuts_male();

        // Cable channel through-hole (exits at flat mating face z = flange_thickness)
        if (include_cable_conduit) {
            translate([0, 0, -chamfer_h - 1])
            cable_channel_bore(chamfer_h + flange_thickness + 2);
        }
    }
}

// ---------- FLANGE JOINT FEMALE ----------
// Attached at the bottom (z=0) of a tube section, sitting flat on the print bed.
// Includes:
//   - Flange plate at z=0..flange_thickness (mating face at z=0).
//   - Socket wall from z=0..lip_length+flange_thickness (15mm total height),
//     tapering smoothly to tube_od at z=15mm.
//   - Internal receiving pocket (d=socket_id) from z=0..lip_length (10mm),
//     with a 45-deg internal transition to tube_id from z=10..13.5mm.
module flange_joint_female(include_cable_conduit=true) {
    socket_od = socket_id + 2*wall_thickness; // Outer socket wall
    joint_height = lip_length + flange_thickness; // 15mm total height
    outer_taper_h = (socket_od - tube_od) / 2;    // 3.5mm 45-deg outer transition

    difference() {
        union() {
            // Flange plate resting flat on build plate (z = 0..flange_thickness)
            cylinder(d=flange_od, h=flange_thickness);

            // Socket outer wall (z = 0 .. joint_height - outer_taper_h)
            cylinder(d=socket_od, h=joint_height - outer_taper_h);

            // 45-deg outer taper from socket_od down to tube_od
            translate([0, 0, joint_height - outer_taper_h])
                cylinder(d1=socket_od, d2=tube_od, h=outer_taper_h);

            // Integrated top cable conduit outer boss through joint height
            if (include_cable_conduit) {
                cable_conduit_outer(joint_height);
            }
        }

        // Receiving pocket for male lip (z = 0..lip_length)
        female_pocket();

        // Main airflow bore through entire joint
        translate([0, 0, -1])
            cylinder(d=tube_id, h=joint_height + 2);

        joint_clip_cuts_female();

        // Cable channel through-bore
        if (include_cable_conduit) {
            translate([0, 0, -1])
            cable_channel_bore(joint_height + 2);
        }
    }
}

// ---------- FLAT CRADLE BASE ----------
// Continuous flat cradle base running from z=0 (build plate) to total_z,
// sitting at Y = -cradle_ground_offset, flush with the flange bottom.
module tube_cradle_base(body_length) {
    body_z_offset = lip_length + flange_thickness;
    total_z = body_z_offset + body_length + flange_thickness;

    difference() {
        translate([-cradle_width/2, -cradle_ground_offset, 0])
            cube([cradle_width, cradle_ground_offset - tube_id/2 + 2, total_z]);

        // Carve out female socket pocket at bottom
        female_pocket();

        // Carve out main tube exterior above female socket so cradle wraps outer wall
        translate([0, 0, -1])
            cylinder(d=tube_id, h=total_z + 2);
    }
}

// ---------- BAYONET BAIT PORT ----------
// Side-mounted (+X direction, Y=0) bayonet port boss and cuts.
// Positioned on +X so it clears the bottom cradle (-Y) and top cable conduit (+Y).
// Uses a 45-deg teardrop inner bore ceiling, a 45-deg lower support gusset up to
// the cap skirt stop, and a 45-deg lower tip bevel so the entire port prints
// vertically with zero >20mm unsupported overhangs and zero degenerate triangles.
bayonet_angle_offset = 42;          // Places 3 slots symmetrically clear of 0-deg bottom bevel

module bayonet_bait_port_boss(z_center) {
    port_tip_x = tube_od/2 + bait_port_neck_height;
    ring_len = bayonet_slot_depth + bayonet_tab_height; // 8mm
    ring_start_x = port_tip_x - ring_len;
    gusset_top_x = port_tip_x - 4.8;      // Meets the 45-deg tip bevel
    // The port is nearly as wide as the tube: start where its sides still meet the wall
    base_x = sqrt(pow(tube_id/2, 2) - pow(bait_port_od/2 + 1, 2));
    gusset_drop = gusset_top_x - (base_x + 1);

    difference() {
        translate([0, 0, z_center])
            rotate([0, 90, 0]) {
                difference() {
                    union() {
                        // Single-body outer neck + 45-deg ring shoulder + bayonet ring
                        translate([0, 0, base_x])
                            cylinder(d=bait_port_od, h=ring_start_x - base_x);
                        translate([0, 0, ring_start_x - 2])
                            cylinder(d1=bait_port_od - 2, d2=bait_port_od + 2, h=2);
                        translate([0, 0, ring_start_x - 0.5])
                            cylinder(d=bait_port_od + 2, h=ring_len + 0.5);

                        // 45-deg lower support gusset (+X_port is -Z_world down)
                        // Slopes at <45 deg from every point on the lower cylinder at gusset_top_x
                        // down to the tube wall.
                        hull() {
                            intersection() {
                                translate([0, 0, base_x + 1])
                                    cylinder(d=bait_port_od + 2, h=gusset_drop);
                                translate([0, -25, base_x + 1])
                                    cube([25, 50, gusset_drop]);
                            }
                            intersection() {
                                translate([gusset_drop + 1, 0, base_x + 1])
                                    cylinder(d=bait_port_od + 2, h=1);
                                translate([0, -25, base_x + 1])
                                    cube([60, 50, 2]);
                            }
                        }
                    }

                    // 45-deg upward bevel on bottom dead center of tip
                    // Eliminates the <45-deg bottom cylinder overhang while staying inside cap_id.
                    translate([20.6, -25, port_tip_x - 5.6])
                        rotate([0, -45, 0])
                            cube([20, 50, 20]);
                }
            }

        // Trim inner end flush with main tube inner bore (tube_id)
        translate([0, 0, z_center - 45])
            cylinder(d=tube_id, h=90);
    }
}

module bayonet_bait_port_cuts(z_center) {
    port_tip_x = tube_od/2 + bait_port_neck_height;
    slot_base_x = port_tip_x - 4.8;      // Aligned with the top of the lower support gusset
    slot_len = port_tip_x - slot_base_x; // 4.8mm
    slot_inner_r = bait_port_od/2 - 1;   // 19mm
    bore_r = 12.5;                       // 25mm inner bore with 45-deg teardrop top

    translate([0, 0, z_center])
        rotate([0, 90, 0]) {
            // 45-deg teardrop through-bore into trap interior (-X_port is +Z_world up,
            // so the teardrop peak at -X_port eliminates the top bore overhang).
            translate([0, 0, tube_id/2 - 6])
                hull() {
                    cylinder(r=bore_r, h=port_tip_x - (tube_id/2 - 6) + 2);
                    translate([-(bore_r - 1.5) * 1.45, 0, 0])
                        cylinder(r=1.5, h=port_tip_x - (tube_id/2 - 6) + 2);
                }

            // The locking lip that starts at 55 deg would begin in mid-air at its outer
            // corner. Cut it level with its inner corner, where the neck carries it.
            lip_angle = bayonet_angle_offset + bayonet_entry_angle/2;
            translate([0, 0, slot_base_x])
                intersection() {
                    difference() {
                        cylinder(r=slot_inner_r + 4, h=slot_len + 1);
                        translate([0, 0, -1])
                            cylinder(r=slot_inner_r - 0.1, h=slot_len + 3);
                    }
                    translate([slot_inner_r * cos(lip_angle) - 0.1, slot_inner_r * sin(lip_angle) - 1, 0])
                        cube([4, 6, slot_len + 1]);
                }

            // 3x cylindrical L-slots at 55, 175, 295 deg (0.2mm radial step between
            // axial and rotational cuts avoids grazing cylindrical surface slivers)
            translate([0, 0, slot_base_x]) {
                for (i = [0 : bayonet_tab_count - 1]) {
                    rotate([0, 0, bayonet_angle_offset + i * (360 / bayonet_tab_count)]) {
                        // Axial entry slot (opens through tip of port)
                        rotate([0, 0, -bayonet_entry_angle/2])
                            rotate_extrude(angle=bayonet_entry_angle)
                                translate([slot_inner_r - 0.15, 0])
                                    square([4.5, slot_len + 1]);

                        // Rotational lock channel at base of slot (with 45-deg upper bevel
                        // matching the 45-deg print-support chamfer on bait_cap's tabs)
                        rotate([0, 0, 2])
                            rotate_extrude(angle=bayonet_rotation + bayonet_entry_angle/2 - 2)
                                polygon(points=[
                                    [slot_inner_r, 0],
                                    [slot_inner_r + 4.2, 0],
                                    [slot_inner_r + 4.2, bayonet_tab_height + 4.6],
                                    [slot_inner_r, bayonet_tab_height + 0.4]
                                ]);
                    }
                }
            }
        }
}

// ---------- TRAP MODULE BASE ----------
// Base tube section with integrated cable channel and optional flange joints.
module trap_module_base(length, male_end=true, female_end=true) {
    body_z_offset = female_end ? lip_length + flange_thickness : 0;

    difference() {
        union() {
            translate([0, 0, body_z_offset]) {
                // Main tube body
                tube(length=length, od=tube_od, wall=wall_thickness);

                // Integrated top cable channel
                cable_conduit_outer(length);
            }

            // Add flange joints
            if (male_end) {
                translate([0, 0, body_z_offset + length])
                    flange_joint_male();
            }

            if (female_end) {
                flange_joint_female();
            }
        }

        // Continuous hollow cable channel through body and flanges
        translate([0, 0, -1])
            cable_channel_bore(body_z_offset + length + (male_end ? flange_thickness + 2 : 2));

        // Ensure main bore is clear through any internal features
        translate([0, 0, body_z_offset - 0.5])
            cylinder(d=tube_id, h=length + (male_end ? flange_thickness + lip_length + 2 : 2));
    }
}

// ---------- SENSOR MOUNTS ----------
// Flat pads on the sides of a tube with rigid seats for the M5Stack units, sensor side toward
// the tube and cable socket up (+Z): hook the lower end behind the two lips, lay the unit flat,
// then snap a unit_strap over it. Only the strap bends, so only the strap wears out.
unit_face_x = tube_od/2 + 6.3;      // Plane the units rest on, from the tube axis; keeps the straps of
                                    // hub and display apart (mm)
unit_low_z = [20, 75];              // Lower end of each unit; leaves room for its plug
unit_lip = 1;                       // Lip height; stays below the hub's outputs (mm)
unit_rail = 1.4;                    // Thickness of the low rails beside the unit (mm)
unit_rail_height = 2.5;             // (mm)
unit_pad_half = unit_width/2 + print_tolerance + unit_rail; // Half the width of a pad (mm)
strap_width = 6.5;                  // (mm)
strap_low = 14.4;                   // Strap's lower edge from the cable end of the unit: the only band clear of
                                    // cable socket, hub outputs and display glass is 7.5 to 15mm (mm)
strap_arm = 1.8;                    // Thickness of the springy arms (mm)
strap_hook = 1.1;                   // Reach of the hooks (mm)
strap_groove_x = -1.2;              // Edge the hooks hold on to, from the pad's face (mm)
eye_window_diameter = 8.5;          // Opening at the unit, widens 45 deg inward

// Rigid seat for one unit: x=0 is the pad, z=0 the unit's lower end. Every overhang
// is 45 degrees or a step of 1mm at most, so it prints upright without support.
// `inset` keeps the sides off the pad's sides and off a line with other seats: both leave
// zero-area triangles in the STL.
module unit_seat(length, inset=0.1) {
    front = unit_thickness + 0.1;               // Just in front of the seated unit
    outer_x = unit_thickness + 2;
    plug_half_width = 6.5;                      // Keeps the plug of the unit below clear
    stop_z = length + 0.7;                      // Play to tilt the unit in
    top_z = stop_z + unit_rail_height + 1.3;

    for (m = [0, 1])
        mirror([0, m, 0])
            translate([0, unit_pad_half - inset, 0])
                rotate([90, 0, 0]) {
                    // Corner ledge with lip
                    linear_extrude(height=unit_pad_half - plug_half_width)
                        polygon([[-1, -outer_x - 2], [outer_x, -1], [outer_x, unit_lip],
                                 [front, unit_lip], [front, -0.2], [-1, -0.2]]);
                    // Low rail
                    translate([0, 0, 0.1]) linear_extrude(height=unit_rail - 0.1)
                        polygon([[-1, -1], [unit_rail_height, -1], [unit_rail_height, top_z], [-1, top_z]]);
                    // End stop, so that a pull on the cable can't slide the unit out
                    translate([0, 0, 0.1]) linear_extrude(height=unit_pad_half - plug_half_width)
                        polygon([[-1, stop_z - 1], [unit_rail_height, stop_z + unit_rail_height],
                                 [unit_rail_height, top_z], [-1, top_z]]);
                }
}

// Notches in both sides of the pad for the strap's hooks, to subtract.
module strap_notches(length) {
    depth = strap_hook + 0.2;
    for (m = [0, 1])
        mirror([0, m, 0])
            translate([strap_groove_x - 3.6, unit_pad_half - depth, length - strap_low - print_tolerance])
                cube([3.6, depth + 5, strap_width + 2*print_tolerance]);
}

// Each unit: [side angle, lower end, case length]. Default is the front body:
// ToF and TMOS on +X, hub on -X. Reaches into the bore: the caller must cut that free.
module unit_mounts(body_length, units=[
    [0, unit_low_z[0], unit_length], [0, unit_low_z[1], unit_length],
    [180, unit_low_z[1], unit_length]]) {
    base_x = tube_id/2 - 2;
    difference() {
        for (m = units)
            rotate([0, 0, m[0]])
                translate([base_x, -unit_pad_half, 0])
                    cube([unit_face_x - base_x, 2*unit_pad_half, lip_length + flange_thickness + body_length + 1]);

        // Keep the female socket clear
        female_pocket();

        for (m = units)
            rotate([0, 0, m[0]])
                translate([unit_face_x, 0, m[1]])
                    strap_notches(m[2]);
    }

    for (i = [0 : len(units) - 1])
        rotate([0, 0, units[i][0]])
            translate([unit_face_x, 0, units[i][1]])
                unit_seat(units[i][2], inset=0.1 + 0.04*i);
}

// Windows for the ToF and TMOS units. The -X side stays solid: the ToF sensor
// measures against it.
module unit_window_cuts() {
    cone_h = unit_face_x - tube_id/2 + 4;       // Starts well inside the bore
    for (z = unit_low_z)
        translate([tube_id/2 - 4, 0, z + unit_eye_z])
            rotate([0, 90, 0])
                cylinder(d1=eye_window_diameter + 2*cone_h, d2=eye_window_diameter, h=cone_h + 0.1);
}

// Opening from the -X side into the cable channel, tall enough to turn a plug.
module conduit_entry_cut(z, height=20) {
    // 45-deg gable, prints without support. 0.2mm clear of the bore walls: flush
    // faces leave zero-area triangles in the STL.
    roof = cable_channel_height/2 - 0.2;
    y = cable_channel_y;
    rotate([90, 0, -90])
        linear_extrude(height=cable_channel_width/2 + cable_channel_wall + 1)
            polygon([[-y - roof, z], [-y + roof, z], [-y + roof, z + height],
                     [-y, z + height + roof], [-y - roof, z + height]]);
}
