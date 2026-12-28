# 3D Printable Models - ShopVac Rat Trap

This directory contains all 3D printable components for the IoT-enabled rat trap system. All parts are designed for standard FDM printers and fit on a **220x220mm build plate**.

## Requirements

- **OpenSCAD 2019.05 or later** is required. The bait station uses `rotate_extrude(angle=...)` which was introduced in 2019.05. Older versions silently ignore the `angle` parameter and produce a full 360-degree revolution, breaking bayonet slot geometry.

## AI-assisted modeling (OpenSCAD MCP)

This repo ships an optional [OpenSCAD MCP server](https://github.com/robertcoop/openscad-mcp)
configuration at `.kiro/settings/mcp.json`. When enabled, it gives an AI
assistant tools to work on these parts with real geometry feedback instead of
guessing:

- `render` the `.scad` files (views, cross-sections, per-part colouring) with a
  stated mm scale, so changes can be seen before printing.
- `measure` exact geometry and extract holes/features — e.g. confirm the
  flange bolt patterns actually line up (the kind of
  hand-synced interface that previously drifted).
- Check assemblies for **interference and clearance**, and judge
  **printability** (ensuring all parts export as watertight 2-manifold single
  solids with supportless print orientations).

It runs via `uvx openscad-mcp` (no clone needed; `uv` is already a project
dependency) and reads only `3d_models/` (`MCP_ALLOWED_PATHS`). It is purely a
development aid — nothing in CI or the build depends on it, and it can be
disabled by setting `"disabled": true` in the config.

## Model Inventory

| File | Description | Supports Needed |
|------|-------------|-----------------|
| `trap_ramp_entrance.scad` | Flat ramp entrance with archway transition to tube | No |
| `trap_body_front.scad` | Front body half (125mm), includes clip-in sensor mounts, cradle base & cable channel | No |
| `bait_station.scad` | Inline bait station section (80mm) with side bayonet port | No |
| `bait_station_camera.scad` | Optional: replaces the bait station (125mm), adds clips for a camera, light and hub | No |
| `bait_cap.scad` | Standalone bayonet-twist cap for bait station port | No |
| `trap_body_rear.scad` | Rear body half (125mm), includes cradle base & cable conduit | No |
| `vacuum_adapter_universal.scad` | Stepped shop vac hose adapter with a slide-in Atom Socket cradle | No |
| `assembly.scad` | Full assembly visualization; `with_camera = true` shows the camera version (not printed) | N/A |

### Shared Libraries (Not Printed)

| File | Purpose |
|------|---------|
| `trap_modules.scad` | All shared parameters, BOM dimensions, and reusable modules |
| `helpers.scad` | Geometry primitives: `tube()`, `flange()`, `rounded_box()` |

## Shared Parameters

All parts include `trap_modules.scad` which defines consistent dimensions:

### Core Tube Dimensions (4" PVC Standard)

```openscad
tube_od = 101.6;          // 4" PVC outer diameter (mm)
wall_thickness = 3.2;     // Tube wall thickness (mm)
tube_id = 95.2;           // Inner diameter (tube_od - 2*wall_thickness)
print_tolerance = 0.3;    // FDM clearance for mating parts (mm)
```

### Flange Joint Parameters

```openscad
flange_od = 130;          // Outer diameter of flange ring (mm)
flange_thickness = 5;     // Height of each flange plate (mm)
lip_length = 10;          // Length of male lip / female socket depth (mm)
bolt_hole_diameter = 4.5; // M4 clearance hole (mm)
bolt_hole_inset = 6.5;    // Bolt circle radius 58.5mm (clears socket wall)
bolt_count = 4;           // Bolts spaced at 90 degrees
bolt_angle_offset = 45;   // 45/135/225/315 deg clears top conduit & bottom cradle
```

### Cable Channel

```openscad
cable_channel_width = 11.5;  // Bore width (mm)
cable_channel_height = 7;    // Bore height; passes a Grove (HY2.0-4P) plug (mm)
cable_channel_wall = 3.2;    // Same as the tube wall (mm)
```

## Joint System

### Bolted Flange Joints (Main Tube Connections)

All major tube-to-tube connections use a **bolted flange joint** system:

1. **Male end**: A slightly undersized lip (tube_od - 2*print_tolerance) extends from a flange plate
2. **Female end**: A socket ring receives the male lip with clearance
3. **Fastening**: 4x M4x16mm bolts pass through aligned flange plates to clamp the joint
4. **Sealing**: The close-fitting lip provides a snug connection; O-ring groove available for split body joint

**Assembly procedure:**
1. Align male lip with female socket
2. Slide parts together until flanges meet
3. Insert 4x M4x16mm bolts through flange holes
4. Tighten evenly in a cross pattern

### Bayonet-Twist Cap (Bait Station Only)

The bait station cap uses a **bayonet-twist** system with 3 L-shaped slots for tool-free access. This is intentional -- the bait cap needs frequent removal and does not require bolt security.

## Print Settings

### Material

- **PETG** (recommended) - Good strength, UV resistant, excellent layer adhesion
- **ASA** (outdoor use) - Superior UV resistance and weatherproofing
- **PLA** (not recommended) - Brittle, poor UV resistance, may warp in heat

### Slicer Settings

| Setting | Value | Notes |
|---------|-------|-------|
| Layer Height | 0.2mm | 0.3mm acceptable for draft prints |
| Infill | 20-40% | 20% for non-structural, 40% for tube bodies |
| Wall Count | 3-4 perimeters | Ensures rodent resistance |
| Top/Bottom Layers | 4-5 | For water resistance |
| Supports | Not needed | Parts designed for supportless printing |
| Bed Adhesion | Brim recommended | For large tube parts |

### Print Orientations

All printable `.scad` files are modeled directly in their as-printed orientation (`z >= 0` resting flat on the build plate, requiring no slicer rotation or supports):

| Model | Orientation | Notes |
|-------|-------------|-------|
| `trap_ramp_entrance` | Upright (wide entrance face down at `z=0`) | Tapers smoothly to top male flange without supports |
| `trap_body_front` | Upright (female flange down at `z=0`) | Side clips, windows and full-length cradle print without supports |
| `trap_body_rear` | Upright (female flange down at `z=0`) | Flanges at top/bottom, full-length cradle base |
| `vacuum_adapter_universal` | Upright (female flange down at `z=0`) | Conical 45° steps, socket cradle and latch print as a single solid |
| `bait_station` | Upright (female flange down at `z=0`) | Side bayonet port prints without supports |
| `bait_station_camera` | Upright (female flange down at `z=0`) | Teardrop camera window prints without supports |
| `bait_cap` | Flat (closed outer face down at `z=0`) | 45° chamfered bayonet tabs print without supports |

## Generating STL Files

> **Note:** OpenSCAD 2019.05+ is required. See [Requirements](#requirements) above.

### Build All Models

```bash
cd 3d_models
for file in *.scad; do
    [ "$file" = "trap_modules.scad" ] && continue  # Skip library
    [ "$file" = "helpers.scad" ] && continue        # Skip library
    [ "$file" = "assembly.scad" ] && continue       # Skip visualization
    openscad -o "${file%.scad}.stl" "$file"
done
```

### Build Single Model

```bash
openscad -o trap_body_front.stl trap_body_front.scad
```

### Using the Build Script

```bash
python .github/scripts/build.py --build
```

## Hardware Required

### Flange Joint Fasteners (per joint)

- 4x M4x16mm bolts (stainless steel)
- 4x M4 washers

The trap has 4 flange joints total (ramp-to-front, front-to-rear, rear-to-adapter, and bait station connections), requiring **16x M4x16mm bolts** and **16x M4 washers** for the complete assembly.

### Split Body Seal

- 1x O-ring (2.5mm cross-section, ~95mm ID, Buna-N or Viton)

### Alignment

- 2x 6mm diameter alignment pins (front/rear body joint)

## Cable Routing

One 1m Grove cable runs through the channel on top of the tube, from an opening in the side of the front body to the vacuum adapter. Pull it through each section as you bolt them together.

## Assembly

See the [Assembly Guide](../docs/hardware/assembly.md). Component sizes are in [Component Dimensions](../docs/hardware/component-dimensions.md).

## Design Philosophy

- **Modular**: Each section is a separate print connected by bolted flanges
- **Supportless**: All parts designed to print without support material
- **Robust**: 3.2mm wall thickness resists rodent damage
- **Serviceable**: Flange joints allow full disassembly for cleaning and cable access
- **Standard sized**: Every part fits a 220x220mm build plate
- **Consistent**: All dimensions derive from `trap_modules.scad` shared library

## Post-Processing

1. **Clean holes** with a 4mm drill bit (for M4 bolt holes)
2. **Test fit** alignment pins and adjust with a file if needed
3. **Sand** flange faces for better sealing (220-400 grit)
4. **Dry-fit** all joints before final assembly with cables

---

**Last Updated:** 2025-01-15
**Models:** 6 printable parts + 1 assembly visualization
**Shared Libraries:** 2 (trap_modules.scad, helpers.scad)
**Build Plate:** All parts fit 220x220mm
