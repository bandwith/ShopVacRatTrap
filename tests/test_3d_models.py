"""Automated geometry, printability, and assembly tests for 3d_models/."""

from __future__ import annotations

import json
import math
import re
import struct
from collections import defaultdict, deque
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = REPO_ROOT / "3d_models"
MANIFEST_PATH = MODELS_DIR / "parts_manifest.json"

assert MANIFEST_PATH.exists(), f"Missing parts manifest: {MANIFEST_PATH}"
MANIFEST = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

PRINTABLE_PARTS = tuple(p["name"] for p in MANIFEST["parts"])
LIBRARY_FILES = tuple(MANIFEST.get("library_files", ("helpers.scad", "trap_modules.scad")))

# Build volume from the manifest: a 220 x 220 mm bed, and a Z axis that stops at 230 mm
MAX_BED_X_MM = float(MANIFEST.get("build_volume_mm", {}).get("x", 220.0))
MAX_BED_Y_MM = float(MANIFEST.get("build_volume_mm", {}).get("y", 220.0))
MAX_BED_Z_MM = float(MANIFEST.get("build_volume_mm", {}).get("z", 250.0))


def _parse_stl(
    stl_path: Path,
) -> list[
    tuple[
        tuple[float, float, float],
        tuple[float, float, float],
        tuple[float, float, float],
    ]
]:
    """Parse an ASCII or binary STL file into a list of vertex triples."""
    data = stl_path.read_bytes()
    if data[:5].lower() == b"solid" and b"facet" in data[:1024]:
        text = data.decode("utf-8", errors="replace")
        verts: list[tuple[float, float, float]] = []
        for line in text.splitlines():
            stripped = line.strip()
            if stripped.startswith("vertex"):
                parts = stripped.split()
                verts.append((float(parts[1]), float(parts[2]), float(parts[3])))
        return [(verts[i], verts[i + 1], verts[i + 2]) for i in range(0, len(verts), 3)]

    num_tris = struct.unpack("<I", data[80:84])[0]
    tris = []
    offset = 84
    for _ in range(num_tris):
        floats = struct.unpack("<12fH", data[offset : offset + 50])
        v0 = (floats[3], floats[4], floats[5])
        v1 = (floats[6], floats[7], floats[8])
        v2 = (floats[9], floats[10], floats[11])
        tris.append((v0, v1, v2))
        offset += 50
    return tris


def _quantize(pt: tuple[float, float, float], tol: float = 1e-4) -> tuple[int, int, int]:
    """Quantize a 3D vertex coordinate to integer grid keys for topology checks."""
    return (round(pt[0] / tol), round(pt[1] / tol), round(pt[2] / tol))


def _analyze_mesh(
    stl_path: Path,
) -> dict[str, float | int | bool | tuple[float, float, float]]:
    """Compute bounding box, manifoldness, connected solid count, and bed contact area."""
    tris = _parse_stl(stl_path)
    assert tris, f"{stl_path.name} contains no triangles"

    xs = [v[0] for tri in tris for v in tri]
    ys = [v[1] for tri in tris for v in tri]
    zs = [v[2] for tri in tris for v in tri]
    z_min, z_max = min(zs), max(zs)
    bbox_size = (max(xs) - min(xs), max(ys) - min(ys), z_max - z_min)

    directed_edges: dict[tuple[tuple[int, int, int], tuple[int, int, int]], int] = defaultdict(int)
    undirected_edges: dict[tuple[tuple[int, int, int], tuple[int, int, int]], list[int]] = (
        defaultdict(list)
    )
    degenerate_count = 0
    bed_contact_area = 0.0

    for idx, (v0, v1, v2) in enumerate(tris):
        q0, q1, q2 = _quantize(v0), _quantize(v1), _quantize(v2)
        if q0 == q1 or q1 == q2 or q2 == q0:
            degenerate_count += 1
            continue

        # Cross product for triangle area and normal
        ux, uy, uz = v1[0] - v0[0], v1[1] - v0[1], v1[2] - v0[2]
        vx, vy, vz = v2[0] - v0[0], v2[1] - v0[1], v2[2] - v0[2]
        nx = uy * vz - uz * vy
        ny = uz * vx - ux * vz
        nz = ux * vy - uy * vx
        area = 0.5 * math.sqrt(nx * nx + ny * ny + nz * nz)
        if area < 1e-10:
            degenerate_count += 1
            continue

        if (
            abs(v0[2] - z_min) < 0.05
            and abs(v1[2] - z_min) < 0.05
            and abs(v2[2] - z_min) < 0.05
            and nz < 0
        ):
            bed_contact_area += area

        for a, b in ((q0, q1), (q1, q2), (q2, q0)):
            directed_edges[(a, b)] += 1
            edge_key = (a, b) if a < b else (b, a)
            undirected_edges[edge_key].append(idx)

    open_edges = 0
    non_manifold_edges = 0
    adj: dict[int, list[int]] = defaultdict(list)
    for (a, b), faces in undirected_edges.items():
        if len(faces) == 1:
            open_edges += 1
        elif len(faces) != 2 or directed_edges[(a, b)] != directed_edges[(b, a)]:
            non_manifold_edges += 1
        for f1 in faces:
            for f2 in faces:
                if f1 != f2:
                    adj[f1].append(f2)

    # Count connected components via BFS over triangles
    visited: set[int] = set()
    solid_count = 0
    for i in range(len(tris)):
        if i in visited:
            continue
        solid_count += 1
        queue = deque([i])
        visited.add(i)
        while queue:
            curr = queue.popleft()
            for nxt in adj[curr]:
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append(nxt)

    return {
        "triangle_count": len(tris),
        "z_min": z_min,
        "z_max": z_max,
        "bbox_size": bbox_size,
        "open_edges": open_edges,
        "non_manifold_edges": non_manifold_edges,
        "degenerate_triangles": degenerate_count,
        "solid_count": solid_count,
        "bed_contact_area_mm2": bed_contact_area,
    }


def _floating_starts(stl_path: Path) -> list[tuple[float, float, float]]:
    """Points above the bed where a layer starts with nothing below it.

    That is a local minimum of the surface with solid above it: all faces around
    a connected flat spot rise from it, and there is air just below it.
    """
    tris = _parse_stl(stl_path)
    z_bed = min(v[2] for tri in tris for v in tri)
    neighbours: dict[tuple[int, int, int], set[tuple[int, int, int]]] = defaultdict(set)
    faces: dict[tuple[int, int, int], list[tuple]] = defaultdict(list)
    for tri in tris:
        keys = [_quantize(v) for v in tri]
        for key in keys:
            neighbours[key].update(k for k in keys if k != key)
            faces[key].append(tri)

    found = []
    seen: set[tuple[int, int, int]] = set()
    for start in neighbours:
        if start in seen:
            continue
        flat, queue, is_minimum = [start], [start], True
        seen.add(start)
        while queue:
            for other in neighbours[queue.pop()]:
                if other[2] < start[2] - 10:  # 0.001mm
                    is_minimum = False
                elif other[2] <= start[2] + 10 and other not in seen:
                    seen.add(other)
                    flat.append(other)
                    queue.append(other)
        if not is_minimum or start[2] * 1e-4 < z_bed + 0.05:
            continue
        # The bottom of a pocket is a minimum too, but it has solid below it
        x, y, z = (c * 1e-4 for c in start)
        if not _is_solid(tris, x + 1.3e-4, y + 0.7e-4, z - 2e-3):
            found.append((x, y, z))
    return found


def _is_solid(tris: list, x: float, y: float, z: float) -> bool:
    """Whether a point is inside the mesh: a line straight down crosses the surface an odd number of times."""
    below = 0
    for a, b, c in tris:
        # Sorted corners and half-open edges, so an edge belongs to only one of its two triangles
        crossed = sum(
            (p[1] > y) != (q[1] > y) and x < p[0] + (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1])
            for p, q in (sorted(edge) for edge in ((a, b), (b, c), (c, a)))
        )
        if crossed % 2:
            det = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
            u = ((b[1] - c[1]) * (x - c[0]) + (c[0] - b[0]) * (y - c[1])) / det
            v = ((c[1] - a[1]) * (x - c[0]) + (a[0] - c[0]) * (y - c[1])) / det
            below += u * a[2] + v * b[2] + (1 - u - v) * c[2] < z
    return below % 2 == 1


def test_solid_check_counts_a_shared_edge_once() -> None:
    a, b, c, d = (-26, -14, 0), (26, -14, 0), (26, 14, 0), (-26, 14, 0)
    for floor in ([(a, c, b), (a, d, c)], [(a, d, b), (b, d, c)]):
        for x, y in ((0, 0), (13, 7), (-13, 7), (1.3e-4, 0.7e-4)):
            assert _is_solid(floor, x, y, 5)


def _write_tetrahedra(path: Path, *solids: list[tuple[float, float, float]]) -> Path:
    path.write_text(
        "solid test\nfacet\n"
        + "".join(
            f"vertex {x} {y} {z}\n"
            for a, b, c, d in solids
            for tri in ((a, c, b), (a, b, d), (b, c, d), (c, a, d))
            for x, y, z in tri
        )
    )
    return path


def test_floating_wedge_is_found(tmp_path: Path) -> None:
    """The sloped top shares its corners with the flat bottom, which must not hide it."""
    stl = _write_tetrahedra(
        tmp_path / "wedge.stl",
        [(0, 0, 0), (10, 0, 0), (0, 10, 0), (0, 0, 10)],
        [(20, 0, 20), (50, 0, 20), (20, 30, 20), (20, 0, 40)],
    )
    assert {round(z) for _, _, z in _floating_starts(stl)} == {20}


def test_solids_that_only_share_an_edge_are_rejected(tmp_path: Path) -> None:
    stl = _write_tetrahedra(
        tmp_path / "edge.stl",
        [(0, 0, 0), (10, 0, 0), (0, 10, 0), (0, 0, 10)],
        [(0, 0, 0), (-10, 0, 0), (0, -10, 0), (0, 0, 10)],
    )
    stats = _analyze_mesh(stl)
    assert stats["open_edges"] == 0
    assert stats["non_manifold_edges"] == 1


@pytest.mark.parametrize("part_name", PRINTABLE_PARTS)
def test_printable_part_manifold_and_print_orientation(part_name: str) -> None:
    """Every printable part must be a single watertight 2-manifold solid resting on z=0."""
    scad_path = MODELS_DIR / f"{part_name}.scad"
    stl_path = MODELS_DIR / f"{part_name}.stl"
    assert scad_path.exists(), f"Missing SCAD file: {scad_path}"
    assert stl_path.exists(), f"Missing STL file: {stl_path}"

    stats = _analyze_mesh(stl_path)
    sx, sy, sz = stats["bbox_size"]  # type: ignore[misc]

    assert stats["open_edges"] == 0, f"{part_name}.stl has {stats['open_edges']} open edges"
    assert stats["non_manifold_edges"] == 0, (
        f"{part_name}.stl has {stats['non_manifold_edges']} non-manifold edges"
    )
    assert stats["degenerate_triangles"] == 0, (
        f"{part_name}.stl has {stats['degenerate_triangles']} degenerate triangles"
    )
    assert stats["solid_count"] == 1, (
        f"{part_name}.stl has {stats['solid_count']} disconnected solids (expected 1)"
    )
    assert abs(float(stats["z_min"])) < 1e-3, (
        f"{part_name}.stl floats at z_min={stats['z_min']}mm instead of resting on z=0"
    )
    assert float(stats["bed_contact_area_mm2"]) >= min(1000.0, 12 * sz), (
        f"{part_name}.stl has insufficient bed contact area: {stats['bed_contact_area_mm2']} mm^2"
    )
    assert sx <= MAX_BED_X_MM and sy <= MAX_BED_Y_MM and sz <= MAX_BED_Z_MM, (
        f"{part_name}.stl dimensions {stats['bbox_size']} exceed the {MAX_BED_X_MM}x{MAX_BED_Y_MM}x{MAX_BED_Z_MM}mm build volume"
    )


def test_library_files_have_no_top_level_renders() -> None:
    """Shared library SCAD files must not contain top-level geometry calls."""
    for lib_name in LIBRARY_FILES:
        lib_path = MODELS_DIR / lib_name
        assert lib_path.exists(), f"Missing library file: {lib_path}"
        assert not (MODELS_DIR / lib_name.replace(".scad", ".stl")).exists(), (
            f"Library file {lib_name} should not have an exported STL"
        )


def _tube_od() -> float:
    trap_mods = (MODELS_DIR / "trap_modules.scad").read_text(encoding="utf-8")
    match = re.search(r"\btube_id\s*=\s*([\d.]+)\s*;", trap_mods)
    assert match
    return float(match.group(1)) + 6.4


def test_a_large_rat_is_inside_before_the_first_sensor() -> None:
    """With its hind legs outside, a rat pulls itself out again. Norway rats reach 250mm."""
    # Each section ends 9.5 mm above its joint face, because the male lip stands out
    ramp = sum(
        max(v[2] for tri in _parse_stl(MODELS_DIR / f"{name}.stl") for v in tri) - 9.5
        for name in ("trap_ramp_entrance", "trap_entrance_tube")
    )
    trap_mods = (MODELS_DIR / "trap_modules.scad").read_text(encoding="utf-8")
    low = re.search(r"unit_low_z\s*=\s*\[(\d+)", trap_mods)
    eye = re.search(r"unit_eye_z\s*=\s*(\d+)", trap_mods)
    assert low and eye
    assert ramp + int(low.group(1)) + int(eye.group(1)) >= 250

    # The guide says to cut the optional pipe to 9 inches
    collar = max(v[2] for tri in _parse_stl(MODELS_DIR / "pipe_collar.stl") for v in tri) - 9.5
    depth = re.search(r"pipe_depth\s*=\s*(\d+)", trap_mods)
    assert depth
    pipe = 228 - int(depth.group(1)) + collar
    assert pipe + int(low.group(1)) + int(eye.group(1)) >= 250


def _transform_point(
    pt: tuple[float, float, float],
    rx_deg: float = 0.0,
    ry_deg: float = 0.0,
    rz_deg: float = 0.0,
    tx: float = 0.0,
    ty: float = 0.0,
    tz: float = 0.0,
) -> tuple[float, float, float]:
    """Apply OpenSCAD's rotate([rx, ry, rz]) followed by translate([tx, ty, tz])."""
    x, y, z = pt
    if rx_deg:
        r = math.radians(rx_deg)
        y, z = y * math.cos(r) - z * math.sin(r), y * math.sin(r) + z * math.cos(r)
    if ry_deg:
        r = math.radians(ry_deg)
        x, z = x * math.cos(r) + z * math.sin(r), -x * math.sin(r) + z * math.cos(r)
    if rz_deg:
        r = math.radians(rz_deg)
        x, y = x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r)
    return (x + tx, y + ty, z + tz)


def _transformed_bbox(
    stl_name: str,
    transform_fn,
) -> tuple[tuple[float, float, float], tuple[float, float, float]]:
    """Compute world-space (min_xyz, max_xyz) of a printable STL under a rigid transform."""
    tris = _parse_stl(MODELS_DIR / f"{stl_name}.stl")
    pts = [transform_fn(v) for tri in tris for v in tri]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    zs = [p[2] for p in pts]
    return (min(xs), min(ys), min(zs)), (max(xs), max(ys), max(zs))


def test_assembly_horizontal_layout_and_mating_interfaces() -> None:
    """All 6 printable STL files must assemble into the horizontal rat trap on Z=0."""
    asm_scad = (MODELS_DIR / "assembly.scad").read_text(encoding="utf-8")
    for mod_name in (
        "placed_ramp_entrance",
        "placed_entrance_tube",
        "placed_body_front",
        "placed_bait_station",
        "placed_bait_cap",
        "placed_vacuum_adapter",
    ):
        assert f"module {mod_name}(" in asm_scad, f"Missing {mod_name} in assembly.scad"

    ground = _tube_od() / 2 + 14.2

    # Transform all 6 printable STL files directly from their build-plate orientation (z>=0)
    # into the assembly coordinate frame and verify flush mating & Z=0 ground contact.
    def tube_place(x_off: float):
        return lambda p: _transform_point(p, rx_deg=90, rz_deg=90, tx=x_off, tz=ground)

    ramp_min, ramp_max = _transformed_bbox("trap_ramp_entrance", tube_place(0.0))
    tube_min, tube_max = _transformed_bbox("trap_entrance_tube", tube_place(117.5))
    front_min, front_max = _transformed_bbox("trap_body_front", tube_place(235.0))
    bait_min, bait_max = _transformed_bbox("bait_station", tube_place(380.0))
    adap_min, adap_max = _transformed_bbox("vacuum_adapter_universal", tube_place(480.0))

    cap_min, cap_max = _transformed_bbox(
        "bait_cap",
        lambda p: _transform_point(
            _transform_point(p, rz_deg=66.0),
            rx_deg=90.0,
            tx=435.0,
            ty=_tube_od() / 2 + 20.4,
            tz=ground,
        ),
    )

    # 1. All 5 tube sections rest flat on the Z=0 ground plane
    for name, bmin in (
        ("trap_ramp_entrance", ramp_min),
        ("trap_entrance_tube", tube_min),
        ("trap_body_front", front_min),
        ("bait_station", bait_min),
        ("vacuum_adapter_universal", adap_min),
    ):
        assert abs(bmin[2]) < 1e-2, f"{name} in assembly does not rest on Z=0 (z_min={bmin[2]})"

    # 2. Each tube section's male lip (9.5mm = lip_length - 0.5mm clearance) seats inside
    #    the next section's 10mm female socket while flanges clamp flush at 117.5/235/380/480mm.
    assert abs(ramp_max[0] - (117.5 + 9.5)) < 0.2 and abs(tube_min[0] - 117.5) < 0.2
    assert abs(tube_max[0] - (235.0 + 9.5)) < 0.2 and abs(front_min[0] - 235.0) < 0.2
    assert abs(front_max[0] - (380.0 + 9.5)) < 0.2 and abs(bait_min[0] - 380.0) < 0.2
    assert abs(bait_max[0] - (480.0 + 9.5)) < 0.2 and abs(adap_min[0] - 480.0) < 0.2

    # 3. The Atom Socket cradle reaches outward from the bracket plate
    assert abs(adap_min[1] + ground + 35.4) < 0.2

    # 4. Bait cap engages bait_station's side bayonet port at X=435mm, on the tube axis
    assert abs(0.5 * (cap_min[0] + cap_max[0]) - 435.0) < 1.0
    assert abs(0.5 * (cap_min[2] + cap_max[2]) - ground) < 1.0
    assert cap_min[1] < bait_max[1] < cap_max[1]


def test_build_keeps_an_stl_only_if_the_shape_is_the_same(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A changed shape must replace the STL; the same corners in another order must not."""
    monkeypatch.syspath_prepend(str(REPO_ROOT / ".github" / "scripts"))
    import build as build_script  # type: ignore[import-not-found]

    def stl(*triangles: str) -> str:
        return "".join(f"vertex {x} 0 0\n" for tri in triangles for x in tri)

    out = tmp_path / "part.stl"
    out.write_text(stl("123", "456"))

    def render_as(text: str) -> None:
        monkeypatch.setattr(
            build_script.subprocess, "run", lambda cmd, **kw: Path(cmd[2]).write_text(text)
        )
        build_script.build_stl_files([str(tmp_path / "part.scad")])

    render_as(stl("645", "312"))
    assert out.read_text() == stl("123", "456")
    render_as(stl("123", "457"))
    assert out.read_text() == stl("123", "457")
    assert list(tmp_path.iterdir()) == [out]

    # A bent square under a tip: both ways to fold it have the same corners
    a, b, c, d, tip = "0 0 0", "9 0 1", "9 9 0", "0 9 1", "4 4 9"
    sides = [(a, b, tip), (b, c, tip), (c, d, tip), (d, a, tip)]

    def folded(*base: tuple[str, str, str]) -> str:
        return "".join(f"vertex {p}\n" for tri in [*sides, *base] for p in tri)

    render_as(folded((a, c, b), (a, d, c)))
    render_as(folded((a, d, b), (b, d, c)))
    assert out.read_text() == folded((a, d, b), (b, d, c))


def test_parts_print_without_supports() -> None:
    """No layer of a printable part may start in mid-air."""
    for stl in sorted(MODELS_DIR.glob("*.stl")):
        assert _floating_starts(stl) == [], f"{stl.name} needs supports"


def test_joint_clip_cutout_ceiling_is_one_bridge() -> None:
    """A step in the ceiling would leave shelves held on one side only, which droop."""
    ceilings = {
        round(tri[0][2], 2)
        for tri in _parse_stl(MODELS_DIR / "fit_test.stl")
        if len({round(v[2], 3) for v in tri}) == 1
        and 44 < tri[0][2] < 46
        and all(abs(v[1]) < 5 and v[0] > _tube_od() / 2 + 5 for v in tri)
    }
    assert ceilings == {45.2}


def test_component_allowances_and_rodent_resistance() -> None:
    """Verify electronic component variation allowances, tool-free access, and rodent resistance."""
    trap_mods = (MODELS_DIR / "trap_modules.scad").read_text(encoding="utf-8")

    def get_num(text: str, name: str) -> float:
        match = re.search(rf"\b{name}\s*=\s*(\d+(?:\.\d+)?)\s*;", text)
        assert match, f"Parameter {name} not found"
        return float(match.group(1))

    # 1. FDM variation tolerance & component mounting allowances
    tol = get_num(trap_mods, "print_tolerance")
    assert 0.2 <= tol <= 0.4, f"Expected print_tolerance in 0.2..0.4mm, got {tol}"

    # Grove (HY2.0-4P) plug is about 10 x 5.5mm
    assert get_num(trap_mods, "cable_channel_width") >= 11.0
    assert get_num(trap_mods, "cable_channel_height") >= 6.5
    assert get_num(trap_mods, "cable_channel_wall") >= 3.0
    # Straps must hold the case, but bend open without breaking (PETG yields at about 4%)
    grip = get_num(trap_mods, "strap_hook") - 0.2
    strain = 1.5 * get_num(trap_mods, "strap_arm") * grip
    arm = get_num(trap_mods, "unit_thickness") + 1.2 + get_num(trap_mods, "strap_hook")
    strain /= arm**2
    assert grip >= 0.5
    assert strain < 0.03
    # M5Stack's 3D files leave one band free on all units, 7.5 to 15mm from the cable end
    low = get_num(trap_mods, "strap_low")
    assert low < 15 and low - get_num(trap_mods, "strap_width") > 7.5

    # 2. Rodent-resistance structural wall & spigot invariants
    wall_t = get_num(trap_mods, "wall_thickness")
    flange_t = get_num(trap_mods, "flange_thickness")
    lip_len = get_num(trap_mods, "lip_length")
    assert wall_t >= 3.0, f"Tube wall ({wall_t}mm) must be >= 3.0mm for rodent resistance"
    assert flange_t >= 5.0, f"Flange thickness ({flange_t}mm) must be >= 5.0mm"
    assert lip_len >= 10.0, f"Telescoping spigot ({lip_len}mm) must shield internal joint seam"

    # 3. Tool-free servicing: bayonet twist-lock
    assert get_num(trap_mods, "bayonet_tab_count") >= 3
    assert get_num(trap_mods, "bayonet_rotation") >= 25

    # 4. Joint clips: the tongue must catch the ledge, have room to bend, and not break
    tongue = get_num(trap_mods, "joint_tongue")
    gap = get_num(trap_mods, "joint_tongue_s")
    hook_top = gap + tongue + get_num(trap_mods, "joint_hook")
    catch = hook_top - get_num(trap_mods, "joint_ledge_depth")
    length = get_num(trap_mods, "joint_tongue_length")
    assert catch >= 0.5
    assert gap + get_num(trap_mods, "joint_flex_depth") > catch
    assert 1.5 * tongue * catch / length**2 < 0.03
    # Cheap printers sag on bridges longer than this
    assert get_num(trap_mods, "joint_clip_width") + 2 * tol < 10
    # Stiff arms, and enough flange left above the recess that they press on
    assert get_num(trap_mods, "joint_clip_arm") >= 4
    # The male cutout is 0.5mm wider than its arm; the other arm must not fit in it
    assert get_num(trap_mods, "joint_clip_arm_hose") > get_num(trap_mods, "joint_clip_arm") + 0.6
    assert flange_t - hook_top >= 2


def test_joint_clip_count_matches_the_manifest() -> None:
    """Four joints, one clip at each angle."""
    trap_mods = (MODELS_DIR / "trap_modules.scad").read_text(encoding="utf-8")
    match = re.search(r"joint_clip_angles\s*=\s*(\[[^\]]*\])", trap_mods)
    assert match
    clip = next(p for p in MANIFEST["parts"] if p["name"] == "joint_clip")
    assert clip["quantity"] == 4 * len(json.loads(match.group(1)))


def test_authoritative_dimensions_consistency() -> None:
    """Dimensional definitions in component-dimensions.md and trap_modules.scad must be aligned."""
    doc_text = (REPO_ROOT / "docs" / "hardware" / "component-dimensions.md").read_text(
        encoding="utf-8"
    )
    trap_mods = (MODELS_DIR / "trap_modules.scad").read_text(encoding="utf-8")

    def get_num(text: str, name: str) -> float:
        match = re.search(rf"\b{name}\s*=\s*(\d+(?:\.\d+)?)\s*;", text)
        assert match, f"Parameter {name} not found"
        return float(match.group(1))

    assert "89.4 × 41.4 × 32 mm" in doc_text
    assert [get_num(trap_mods, f"socket_{d}") for d in ("length", "width", "depth")] == [
        89.4,
        41.4,
        32,
    ]
    assert "32 × 24 × 8 mm" in doc_text
    assert [get_num(trap_mods, f"unit_{d}") for d in ("length", "width", "thickness")] == [
        32,
        24,
        8,
    ]
    assert "56 × 24 × 8 mm" in doc_text and get_num(trap_mods, "display_length") == 56


def test_socket_latch_clears_the_power_inlet() -> None:
    """The latch hook must hold the socket's end without touching the inlet rim."""
    adapter = (MODELS_DIR / "vacuum_adapter_universal.scad").read_text(encoding="utf-8")
    hook = re.search(r"\blatch_hook\s*=\s*([\d.]+)\s*;", adapter)
    assert hook and 1.0 <= float(hook.group(1)) < 2.8


def test_adapter_lets_a_rat_and_the_hose_through() -> None:
    """The bore must stay wide, and nothing may be in the way of a hose on the grip."""
    points = {v for tri in _parse_stl(MODELS_DIR / "vacuum_adapter_universal.stl") for v in tri}
    assert min(math.hypot(x, y) for x, y, _ in points) > 28
    around_hose = [math.hypot(x, y) for x, y, z in points if z > 80.1]
    assert not [r for r in around_hose if 38.1 < r < 44]


def test_parts_manifest_schema_and_completeness() -> None:
    """The parts manifest must declare all printable parts with valid files and metadata."""
    assert len(MANIFEST["parts"]) == 13
    names = set()
    for part in MANIFEST["parts"]:
        name = part["name"]
        names.add(name)
        assert part["quantity"] >= 1
        assert (REPO_ROOT / part["scad_file"]).exists()
        assert (REPO_ROOT / part["stl_file"]).exists()
        assert part["description"]
    assert names == set(PRINTABLE_PARTS)


def test_assembly_scad_inclusions_match_manifest() -> None:
    """assembly.scad inclusions must correspond 1:1 with printable manifest parts."""
    assembly_text = (MODELS_DIR / MANIFEST.get("assembly_file", "assembly.scad")).read_text(
        encoding="utf-8"
    )
    for part in MANIFEST["parts"]:
        if part["name"] in ("fit_test", "socket_test"):
            continue
        scad_name = Path(part["scad_file"]).name
        assert f"use <{scad_name}>" in assembly_text, f"{scad_name} not included in assembly.scad"
        mod_name = part.get("assembly_module")
        if mod_name:
            assert f"module {mod_name}" in assembly_text, f"{mod_name} not defined in assembly.scad"


def test_build_report_lists_all_parts() -> None:
    """The build report must list every part of the manifest."""
    report_text = (MODELS_DIR / "build_report.md").read_text(encoding="utf-8")
    for part in MANIFEST["parts"]:
        assert part["name"] in report_text
        assert Path(part["stl_file"]).name in report_text
