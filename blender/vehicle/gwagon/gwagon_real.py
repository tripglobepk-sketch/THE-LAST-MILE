"""THE LAST MILE — VEH_GWAGON_01 real G-Class model import (Agent 1, T-014).

Uses the free, multi-part 3D-printable "Gelandewagen G-Class" (v57 assembled
body STL) by Anatoliy Larsen (Vorobej72), Thingiverse thing:4807995, archived
at https://archive.org/details/thingiverse-4807995
Attribution / license: see docs/production/CREDITS.md and
DECISIONS.md D-029 (CC-BY 4.0
per the archive.org record; the author's README says cc-sa — recorded as an
open question in DECISIONS.md D-029).

The STL is one mesh (417k tris, no UVs, no textures). This module:
  1. flips it to the film axes (+Y forward, +Z up), scales it to 4.87 m long,
     centres it on the wheelbase and puts the tires on Z = 0,
  2. splits the four wheels off as separate objects (origin at wheel centre)
     so they can spin and steer,
  3. assigns film PBR materials by region: black metallic paint, dark glass,
     rubber tires, alloy rims, LED headlights, red tail lights.

Source file (git-ignored): fetch it first with
    python3 blender/vehicle/gwagon/fetch_gwagon_real.py
Local path: assets/vehicle/VEH_GWAGON_01/src_thingiverse_4807995/files/Gelandewagen_G-Class_v57.stl

Headless run:
    blender -b --factory-startup --python blender/vehicle/gwagon/gwagon_real.py -- \
        --out build/vehicle/VEH_GWAGON_01_real.blend \
        --render build/vehicle/previews --samples 24 --res 1280x720
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time

import bmesh
import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SRC_DIR = os.path.join(REPO, "assets", "vehicle", "VEH_GWAGON_01",
                       "src_thingiverse_4807995", "files")
SRC_STL = os.path.join(SRC_DIR, "Gelandewagen_G-Class_v57.stl")

ROOT_NAME = "VEH_GWAGON_01"
TARGET_LENGTH = 4.87
WHEEL_RADIUS = 0.40
WHEEL_HALF_TRACK = 0.84
AXLE_HALF = 1.445           # 2.89 m wheelbase
# Headlight / tail-light lamp centres measured on the aligned model (metres).
HEADLIGHT_CENTRE = (0.45, 2.235, 1.00)
HEADLIGHT_RADIUS = 0.125
TAILLIGHT_CENTRE = (0.82, -2.18, 1.00)
TAILLIGHT_SIZE = (0.16, 0.04, 0.42)

MAT_ORDER = ["MAT_GWAGON_Paint_Black", "MAT_GWAGON_Glass_Dark",
             "MAT_GWAGON_Trim_Black", "MAT_GWAGON_Chrome", "MAT_GWAGON_Rubber",
             "MAT_GWAGON_Rim", "MAT_GWAGON_Interior_Dark",
             "MAT_GWAGON_Headlight_LED", "MAT_GWAGON_Taillight"]
M_PAINT, M_GLASS, M_TRIM, M_CHROME, M_RUBBER, M_RIM, M_INTERIOR, M_HEAD, M_TAIL = range(9)


def source_available():
    return os.path.exists(SRC_STL)


# --------------------------------------------------------------------------
# Materials (same names/values as gwagon_blockout.py — shared contract)
# --------------------------------------------------------------------------
def _principled(name, base, metallic=0.0, roughness=0.5, coat=0.0, coat_rough=0.03,
                transmission=0.0, ior=1.45, emission=None, emission_strength=0.0):
    mat = bpy.data.materials.get(name)
    if mat is not None:
        return mat
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    b = mat.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1.0)
    b.inputs["Metallic"].default_value = metallic
    b.inputs["Roughness"].default_value = roughness
    b.inputs["IOR"].default_value = ior
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = coat_rough
    if "Transmission Weight" in b.inputs:
        b.inputs["Transmission Weight"].default_value = transmission
    if emission is not None:
        b.inputs["Emission Color"].default_value = (*emission, 1.0)
        b.inputs["Emission Strength"].default_value = emission_strength
    return mat


def make_materials():
    """Material list in MAT_ORDER."""
    return [
        _principled("MAT_GWAGON_Paint_Black", (0.010, 0.011, 0.013), metallic=0.85,
                    roughness=0.22, coat=1.0, coat_rough=0.025),
        # dark tinted glass over a dark interior (D-006: no visible driver)
        _principled("MAT_GWAGON_Glass_Dark", (0.006, 0.008, 0.011), roughness=0.03,
                    coat=1.0, coat_rough=0.015, transmission=0.0, ior=1.52),
        _principled("MAT_GWAGON_Trim_Black", (0.018, 0.018, 0.020), roughness=0.45),
        _principled("MAT_GWAGON_Chrome", (0.82, 0.84, 0.86), metallic=1.0, roughness=0.08),
        _principled("MAT_GWAGON_Rubber", (0.014, 0.014, 0.015), roughness=0.82),
        _principled("MAT_GWAGON_Rim", (0.48, 0.50, 0.52), metallic=1.0, roughness=0.28),
        _principled("MAT_GWAGON_Interior_Dark", (0.012, 0.012, 0.014), roughness=0.85),
        _principled("MAT_GWAGON_Headlight_LED", (0.95, 0.97, 1.0), roughness=0.1,
                    emission=(1.0, 1.0, 1.0), emission_strength=16.0),
        _principled("MAT_GWAGON_Taillight", (0.5, 0.02, 0.015), roughness=0.15,
                    emission=(1.0, 0.035, 0.02), emission_strength=22.0),
    ]


# --------------------------------------------------------------------------
# Import, align, scale
# --------------------------------------------------------------------------
def _import_stl(path):
    before = set(bpy.data.objects)
    try:
        bpy.ops.wm.stl_import(filepath=path)
    except Exception:
        bpy.ops.import_mesh.stl(filepath=path)
    new = [o for o in bpy.data.objects if o not in before]
    obj = new[0]
    for extra in new[1:]:
        bpy.data.objects.remove(extra, do_unlink=True)
    return obj


def _align_and_scale(obj):
    """Film axes, metres, wheelbase centre at origin, tires on Z=0.

    Returns a dict with the measured alignment values.
    """
    me = obj.data
    # 1) the STL nose points to -Y; flip 180 deg about Z so +Y is forward
    for v in me.vertices:
        v.co.x, v.co.y = -v.co.x, -v.co.y
    xs = [v.co.x for v in me.vertices]
    ys = [v.co.y for v in me.vertices]
    zs = [v.co.z for v in me.vertices]
    lo = Vector((min(xs), min(ys), min(zs)))
    hi = Vector((max(xs), max(ys), max(zs)))
    scale = TARGET_LENGTH / (hi.y - lo.y)

    # 2) find the axle centres from the tire contact patches (vertices on the ground)
    cx = (lo.x + hi.x) / 2.0
    front_y, rear_y = [], []
    for v in me.vertices:
        z = (v.co.z - lo.z) * scale
        if z < 0.06:
            y = v.co.y * scale
            (front_y if y > 0 else rear_y).append(y)
    fy = sum(front_y) / len(front_y)
    ry = sum(rear_y) / len(rear_y)
    y_shift = -(fy + ry) / 2.0
    for v in me.vertices:
        v.co = Vector(((v.co.x - cx) * scale,
                       v.co.y * scale + y_shift,
                       (v.co.z - lo.z) * scale))
    me.update()
    return {"scale": round(scale, 6), "axle_front_y": round(fy + y_shift, 3),
            "axle_rear_y": round(ry + y_shift, 3),
            "wheelbase_measured_m": round(fy - ry, 3), "axle_z": 0.0,
            "tire_radius_est": WHEEL_RADIUS}


# --------------------------------------------------------------------------
# Face classification
# --------------------------------------------------------------------------
def _classify(c):
    """Material index + wheel bucket ('FR','FL','RR','RL' or None) for a face."""
    ax = abs(c.x)
    # wheels: inside a cylinder around an axle, outside the body half width
    if ax > 0.655:
        for wy, wy_tag in ((AXLE_HALF, "F"), (-AXLE_HALF, "R")):
            r = math.hypot(c.y - wy, c.z - WHEEL_RADIUS)
            if r < 0.435 and c.z < 0.86:
                tag = wy_tag + ("R" if c.x > 0 else "L")
                return (M_RUBBER if r > 0.255 else M_RIM), tag
    # glass: side windows (recessed face just inside the body side plane)
    if 1.30 < c.z < 1.87 and 0.775 < ax < 0.838 and -1.98 < c.y < 0.95:
        return M_GLASS, None
    # windshield
    if 1.30 < c.z < 1.88 and 0.72 < c.y < 0.95 and ax < 0.78:
        return M_GLASS, None
    # rear window
    if 1.30 < c.z < 1.88 and -2.22 < c.y < -2.02 and ax < 0.72:
        return M_GLASS, None
    # headlight lens discs (front face)
    if c.y > 2.15 and math.hypot(ax - HEADLIGHT_CENTRE[0], c.z - HEADLIGHT_CENTRE[2]) < HEADLIGHT_RADIUS:
        return M_HEAD, None
    # tail light blocks (rear corners)
    if c.y < -2.05 and 0.70 < ax < 0.95 and 0.74 < c.z < 1.30:
        return M_TAIL, None
    return M_PAINT, None


def _lamp_disc(name, radius, loc, mat, coll, root, segments=24):
    """Thin disc facing +Y (the lamp lens). Origin at loc."""
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segments,
                          radius1=radius, radius2=radius, depth=0.02,
                          matrix=Matrix.Rotation(math.radians(-90.0), 4, "X"))
    bm.to_mesh(mesh)
    bm.free()
    ob = bpy.data.objects.new(name, mesh)
    ob.location = Vector(loc)
    ob.parent = root
    coll.objects.link(ob)
    ob.data.materials.append(mat)
    for p in ob.data.polygons:
        p.use_smooth = True
    return ob


def _apply_materials_and_split(obj, coll, root):
    """Split wheels off, assign materials, add lamp geometry + anchors."""
    me = obj.data
    mats = make_materials()
    wheels = {"FL": (-WHEEL_HALF_TRACK, AXLE_HALF), "FR": (WHEEL_HALF_TRACK, AXLE_HALF),
              "RL": (-WHEEL_HALF_TRACK, -AXLE_HALF), "RR": (WHEEL_HALF_TRACK, -AXLE_HALF)}

    # classify every face on the source mesh
    cls = []
    counts = {"glass": 0, "head": 0, "tail": 0, "wheels": 0}
    for p in me.polygons:
        mi, tag = _classify(p.center)
        cls.append((mi, tag))
        if mi == M_GLASS:
            counts["glass"] += 1
        elif mi == M_HEAD:
            counts["head"] += 1
        elif mi == M_TAIL:
            counts["tail"] += 1
        if tag:
            counts["wheels"] += 1

    # ---- body mesh: delete wheel faces, keep the rest ----
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.faces.ensure_lookup_table()
    bm.faces.index_update()
    for f in list(bm.faces):
        mi, tag = cls[f.index]
        f.material_index = mi
    wheel_faces = {}
    for f in list(bm.faces):
        tag = cls[f.index][1]
        if tag:
            wheel_faces.setdefault(tag, []).append(f)
    # copy wheel geometry before deleting it from the body
    wheel_meshes = {}
    for tag, faces in wheel_faces.items():
        idx = set(f.index for f in faces)
        wbm = bmesh.new()
        wbm.from_mesh(me)
        wbm.faces.ensure_lookup_table()
        for f in list(wbm.faces):
            if f.index not in idx:
                wbm.faces.remove(f)
        for f in wbm.faces:
            f.material_index = cls[f.index][0] if f.index < len(cls) else M_RUBBER
        wheel_meshes[tag] = wbm
    for f in list(bm.faces):
        if cls[f.index][1]:
            bm.faces.remove(f)
    bm.to_mesh(me)
    bm.free()
    me.materials.clear()
    for m in mats:
        me.materials.append(m)
    for p in me.polygons:
        p.use_smooth = True
    obj.name = "VEH_GWAGON_01_Body"
    obj.parent = root

    # ---- wheel objects: origin at the wheel centre ----
    for tag, (wx, wy) in wheels.items():
        wbm = wheel_meshes.get(tag)
        if wbm is None:
            continue
        wme = bpy.data.meshes.new("VEH_GWAGON_01_Wheel_%s_Mesh" % tag)
        wbm.to_mesh(wme)
        wbm.free()
        # move geometry into wheel-local space (relative to the hub centre)
        wme.transform(Matrix.Translation(Vector((-wx, -wy, -WHEEL_RADIUS))))
        for m in mats:
            wme.materials.append(m)
        for p in wme.polygons:
            p.use_smooth = True
        wobj = bpy.data.objects.new("VEH_GWAGON_01_Wheel_%s" % tag, wme)
        wobj.empty_display_type = "CIRCLE"
        wobj.empty_display_size = 0.45
        wobj.location = Vector((wx, wy, WHEEL_RADIUS))
        wobj.parent = root
        wobj["wheel_radius_m"] = WHEEL_RADIUS
        coll.objects.link(wobj)

    # ---- animated-lamp helper geometry and anchors ----
    for sx, side in ((-1.0, "L"), (1.0, "R")):
        e = bpy.data.objects.new("VEH_GWAGON_01_HeadlightAnchor_" + side, None)
        e.empty_display_type = "SPHERE"
        e.empty_display_size = 0.08
        e.location = Vector((sx * HEADLIGHT_CENTRE[0], HEADLIGHT_CENTRE[1] + 0.045,
                             HEADLIGHT_CENTRE[2]))
        e.parent = root
        e["light_type"] = "HEADLIGHT_5500K"
        coll.objects.link(e)
        # hot emissive lens cap just in front of the lamp bowl (visible core)
        lens = _lamp_disc("VEH_GWAGON_01_HeadlightLens_" + side, 0.096,
                          Vector((sx * HEADLIGHT_CENTRE[0], HEADLIGHT_CENTRE[1] + 0.012,
                                  HEADLIGHT_CENTRE[2])), mats[M_HEAD], coll, root)
        lens["role"] = "emissive lamp lens"
        e2 = bpy.data.objects.new("VEH_GWAGON_01_TailAnchor_" + side, None)
        e2.empty_display_type = "SPHERE"
        e2.empty_display_size = 0.06
        e2.location = Vector((sx * TAILLIGHT_CENTRE[0], TAILLIGHT_CENTRE[1] - 0.09,
                              TAILLIGHT_CENTRE[2]))
        e2.parent = root
        coll.objects.link(e2)
    counts["triangles"] = sum(len(p.vertices) - 2 for p in me.polygons)
    return counts


def build_gwagon_real(collection=None, root_name=ROOT_NAME):
    """Import the real G-Class STL and return the asset root empty."""
    if not source_available():
        raise RuntimeError(
            "Real G-Wagon STL not found: %s\nRun: python3 "
            "blender/vehicle/gwagon/fetch_gwagon_real.py" % SRC_STL)
    scene = bpy.context.scene
    coll = collection or bpy.data.collections.get(root_name)
    if coll is None:
        coll = bpy.data.collections.new(root_name)
        scene.collection.children.link(coll)
    obj = _import_stl(SRC_STL)
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    coll.objects.link(obj)
    alignment = _align_and_scale(obj)

    root = bpy.data.objects.new(root_name, None)
    root.empty_display_type = "ARROWS"
    root.empty_display_size = 0.5
    root["asset_id"] = "VEH_GWAGON_01"
    root["source"] = ("Gelandewagen G-Class v57 by Anatoliy Larsen (Vorobej72), "
                      "Thingiverse 4807995, CC-BY 4.0 (archive.org record)")
    root["model_state"] = "REAL MODEL (STL import, restyled materials)"
    root["length_m"] = TARGET_LENGTH
    root["wheelbase_m"] = 2.89
    root["tire_radius_m"] = WHEEL_RADIUS
    coll.objects.link(root)
    counts = _apply_materials_and_split(obj, coll, root)

    # smooth shading with a sharp-edge angle (keeps the print facets clean)
    try:
        for o in [obj] + [c for c in obj.children if c.type == "MESH"]:
            with bpy.context.temp_override(object=o, active_object=o,
                                           selected_editable_objects=[o]):
                bpy.ops.object.shade_auto_smooth(angle=math.radians(38.0))
    except Exception as exc:  # pragma: no cover - depends on Blender build
        print("GWAGON_REAL smooth-shading fallback:", exc)
    return root, alignment, counts


# --------------------------------------------------------------------------
# Measure
# --------------------------------------------------------------------------
def measure(root):
    deps = bpy.context.evaluated_depsgraph_get()
    lo = Vector((1e9, 1e9, 1e9))
    hi = Vector((-1e9, -1e9, -1e9))
    body_half_width = 0.0
    tris = 0
    for obj in bpy.context.scene.objects:
        if obj.type != "MESH" or not _descends(obj, root):
            continue
        ev = obj.evaluated_get(deps)
        me = ev.to_mesh()
        mw = ev.matrix_world
        for v in me.vertices:
            w = mw @ v.co
            for i in range(3):
                lo[i] = min(lo[i], w[i])
                hi[i] = max(hi[i], w[i])
            if w.z < 1.18:
                body_half_width = max(body_half_width, abs(w.x))
        me.calc_loop_triangles()
        tris += len(me.loop_triangles)
        ev.to_mesh_clear()
    size = hi - lo
    return {"min": [round(v, 4) for v in lo], "max": [round(v, 4) for v in hi],
            "size_m": [round(v, 4) for v in size],
            "length_m": round(size.y, 4), "width_with_mirrors_m": round(size.x, 4),
            "body_width_m": round(2 * body_half_width, 4),
            "height_m": round(size.z, 4), "triangles": tris}


def _descends(obj, root):
    p = obj
    while p is not None:
        if p == root:
            return True
        p = p.parent
    return False


# --------------------------------------------------------------------------
# Studio preview
# --------------------------------------------------------------------------
def _area(scene, name, loc, energy, size, color=(1, 1, 1), target=(0, 0, 1.0)):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = energy
    data.size = size
    data.color = color
    ob = bpy.data.objects.new(name, data)
    ob.location = Vector(loc)
    ob.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(ob)
    return ob


def studio_previews(out_dir, samples=24, res=(1280, 720)):
    os.makedirs(out_dir, exist_ok=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = int(samples)
    scene.cycles.use_denoising = True
    scene.cycles.adaptive_threshold = 0.02
    scene.render.resolution_x, scene.render.resolution_y = res
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    world = bpy.data.worlds.new("Studio_World")
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.03, 0.034, 0.042, 1.0)
    bg.inputs["Strength"].default_value = 0.6
    scene.world = world
    floor_mat = _principled("MAT_Studio_Floor", (0.07, 0.075, 0.08), roughness=0.2)
    fm = bpy.data.meshes.new("Studio_Floor")
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=30.0)
    bm.to_mesh(fm)
    bm.free()
    fobj = bpy.data.objects.new("Studio_Floor", fm)
    scene.collection.objects.link(fobj)
    fobj.data.materials.append(floor_mat)
    _area(scene, "Studio_Key", (4.5, 5.0, 4.5), 1600.0, 4.0, (1.0, 0.97, 0.94))
    _area(scene, "Studio_Rim", (-4.5, -4.0, 3.0), 1400.0, 3.0, (0.72, 0.82, 1.0))
    _area(scene, "Studio_Fill", (-3.5, 5.5, 1.6), 260.0, 5.0, (0.85, 0.90, 1.0))
    _area(scene, "Studio_Top", (0.0, 0.0, 6.5), 420.0, 6.0, (0.9, 0.93, 1.0))
    cam_data = bpy.data.cameras.new("Studio_Cam")
    cam_data.lens = 50.0
    cam = bpy.data.objects.new("Studio_Cam", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    views = [
        ("gwagon_real_front34.png", (4.3, 6.0, 1.55), (0.0, 0.35, 0.95), 50.0),
        ("gwagon_real_side.png", (8.8, -0.1, 1.30), (0.0, 0.0, 0.98), 42.0),
        ("gwagon_real_rear34.png", (-4.3, -6.2, 1.60), (0.0, -0.2, 0.95), 50.0),
    ]
    timing = {}
    for fname, loc, target, lens in views:
        cam.location = Vector(loc)
        cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        cam.data.lens = lens
        scene.render.filepath = os.path.join(out_dir, fname)
        t = time.time()
        bpy.ops.render.render(write_still=True)
        timing[fname] = round(time.time() - t, 2)
    return timing


def parse_args(argv):
    p = argparse.ArgumentParser(description="Import the real G-Class model")
    p.add_argument("--out", default="build/vehicle/VEH_GWAGON_01_real.blend")
    p.add_argument("--render", default="")
    p.add_argument("--samples", type=int, default=24)
    p.add_argument("--res", default="1280x720")
    p.add_argument("--no-save", action="store_true")
    return p.parse_args(argv)


def main(argv=None):
    argv = list(sys.argv[1:]) if argv is None else argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    args = parse_args(argv)
    res = tuple(int(v) for v in args.res.lower().split("x"))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    t0 = time.time()
    root, alignment, counts = build_gwagon_real()
    bpy.context.view_layer.update()
    m = measure(root)
    print("GWAGON_REAL_ALIGN", json.dumps(alignment))
    print("GWAGON_REAL_FACES", json.dumps(counts))
    print("GWAGON_REAL_MEASURE", json.dumps(m))

    checks = {
        "length_ok": abs(m["length_m"] - 4.87) <= 0.02,
        "body_width_ok": abs(m["body_width_m"] - 1.98) <= 0.05,
        "height_ok": 1.94 <= m["height_m"] <= 2.05,
        "wheels_split": all(("VEH_GWAGON_01_Wheel_" + t) in bpy.data.objects
                            for t in ("FL", "FR", "RL", "RR")),
    }
    ok = all(checks.values())
    print("GWAGON_REAL_SCALE_CHECK", "PASS" if ok else "FAIL", json.dumps(checks))
    result = {"asset_id": "VEH_GWAGON_01", "source": "thingiverse-4807995",
              "alignment": alignment, "faces": counts, "measure": m,
              "checks": checks, "scale_ok": ok,
              "build_seconds": round(time.time() - t0, 2)}
    if args.render:
        timing = studio_previews(args.render, args.samples, res)
        result["previews"] = list(timing.keys())
        result["preview_seconds"] = timing
        print("GWAGON_REAL_PREVIEWS", json.dumps(timing))
    if not args.no_save:
        out = os.path.abspath(args.out)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=out)
        with open(os.path.splitext(out)[0] + ".json", "w") as fh:
            json.dump(result, fh, indent=2)
        print("GWAGON_REAL_SAVED", out)
    print("GWAGON_REAL_BUILD_OK", json.dumps({"scale_ok": ok,
                                              "triangles": m["triangles"]}))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
