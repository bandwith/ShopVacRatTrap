// ShopVac Rat Trap - Joint Clip
// Pushes over both flanges of a tube joint and clicks in; nine hold the trap together.
// The two outer arms carry the load, the thin tongue between them only holds the clip in
// place. All wear is on this part. Prints lying on its side, so the layers run along the arms.

include <trap_modules.scad>

module joint_clip_profile() {
    arm_s = flange_thickness + print_tolerance/2;   // Inner face of the arms, from the mating face
    ear = 3;                                        // To pull on
    tip_x = joint_cut_r + 0.5;
    hook_s = joint_tongue_s + joint_tongue;

    offset(r=-0.8) offset(delta=0.8) {          // Rounds the inner corners
        for (side = [[1, joint_clip_arm], [0, joint_clip_arm_hose]])
            mirror([0, side[0]]) {
                translate([joint_clip_base_r, -1])
                    square([joint_clip_arm, 1 + arm_s + side[1] + ear]);
                polygon([[tip_x, arm_s + 1], [tip_x + 1, arm_s], [joint_clip_base_r + 1, arm_s],
                         [joint_clip_base_r + 1, arm_s + side[1]], [tip_x, arm_s + side[1]]]);
            }
        polygon([[tip_x, joint_tongue_s], [joint_clip_base_r + 1, joint_tongue_s],
                 [joint_clip_base_r + 1, hook_s], [joint_ledge_r - 0.1, hook_s],
                 [joint_ledge_r - 0.1 - joint_hook, hook_s + joint_hook],
                 [tip_x + joint_hook, hook_s + joint_hook], [tip_x, hook_s]]);
    }
}

// The first two layers are smaller, so that they can squash without jamming
module joint_clip() {
    linear_extrude(height=0.41)
        offset(delta=-0.4) joint_clip_profile();
    translate([0, 0, 0.4])
        linear_extrude(height=joint_clip_width - 0.4)
            joint_clip_profile();
}

// ========== RENDER ==========
joint_clip();
