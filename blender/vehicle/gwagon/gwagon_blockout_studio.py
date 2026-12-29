"""THE LAST MILE — VEH_GWAGON_01 blockout: measure, studio preview and CLI (Agent 1).

Split out of gwagon_blockout.py so every Agent 1 module stays small enough to
review and to publish through the GitHub app. The builder (build_gwagon,
materials, geometry) is in gwagon_blockout.py and is re-exported there.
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
from mathutils import Vector

# --------------------------------------------------------------------------
# Summary / validation
# --------------------------------------------------------------------------
def measure(root):
    """World-space bounding box of the built vehicle (evaluated, with modifiers)."""
    deps = bpy.context.evaluated_depsgraph_get()
    lo = Vector((1e9, 1e9, 1e9))
    hi = Vector((-1e9, -1e9, -1e9))
    tris = 0
    for obj in bpy.context.scene.objects:
        if obj.type != "MESH" or not _descends_from(obj, root):
            continue
        ev = obj.evaluated_get(deps)
        me = ev.to_mesh()
        for v in me.vertices:
            w = ev.matrix_world @ v.co
            for i in range(3):
                lo[i] = min(lo[i], w[i])
                hi[i] = max(hi[i], w[i])
        me.calc_loop_triangles()
        tris += len(me.loop_triangles)
        ev.to_mesh_clear()
    size = hi - lo
    return {"min": [round(v, 4) for v in lo], "max": [round(v, 4) for v in hi],
            "size_m": [round(v, 4) for v in size], "triangles": tris}


def _descends_from(obj, root):
    p = obj
    while p is not None:
        if p == root:
            return True
        p = p.parent
    return False


# --------------------------------------------------------------------------
# Studio preview (blockout check, not a film frame)
# --------------------------------------------------------------------------
def studio_scene(root):
    from gwagon_blockout import _principled, add_box  # late import: avoids a circular import
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.use_denoising = True
    scene.render.film_transparent = False
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"

    world = bpy.data.worlds.new("Studio_World")
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.025, 0.028, 0.035, 1.0)
    bg.inputs["Strength"].default_value = 0.35
    scene.world = world

    floor_mat = _principled("MAT_Studio_Floor", base=(0.06, 0.065, 0.07), roughness=0.22)
    floor = add_box("Studio_Floor", (30.0, 30.0, 0.05), (0.0, 0.0, -0.025), floor_mat,
                    scene.collection, bevel=0.0)

    def area(name, loc, energy, size, color=(1, 1, 1), target=(0, 0, 1.0)):
        data = bpy.data.lights.new(name, "AREA")
        data.energy = energy
        data.size = size
        data.color = color
        ob = bpy.data.objects.new(name, data)
        ob.location = Vector(loc)
        direction = Vector(target) - Vector(loc)
        ob.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
        scene.collection.objects.link(ob)
        return ob

    area("Studio_Key", (4.5, 4.0, 4.5), 900.0, 4.0, (1.0, 0.97, 0.94))
    area("Studio_Rim", (-4.5, -3.5, 3.0), 700.0, 3.0, (0.72, 0.82, 1.0))
    area("Studio_Fill", (-3.0, 5.0, 1.6), 180.0, 5.0, (0.85, 0.90, 1.0))
    area("Studio_Top", (0.0, 0.0, 6.0), 300.0, 6.0, (0.9, 0.93, 1.0))

    cam_data = bpy.data.cameras.new("Studio_Cam")
    cam_data.lens = 50.0
    cam = bpy.data.objects.new("Studio_Cam", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    return cam, floor


def _aim(cam, loc, target, lens=50.0):
    cam.location = Vector(loc)
    direction = Vector(target) - Vector(loc)
    cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens


def render_previews(out_dir, samples=32, res=(1280, 720)):
    from gwagon_blockout import ROOT_NAME  # late import: avoids a circular import
    os.makedirs(out_dir, exist_ok=True)
    scene = bpy.context.scene
    cam, _floor = studio_scene(bpy.data.objects[ROOT_NAME])
    scene.cycles.samples = int(samples)
    scene.cycles.adaptive_threshold = 0.02
    scene.render.resolution_x, scene.render.resolution_y = res
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    views = [
        ("gwagon_studio_front34.png", (4.6, 6.2, 1.55), (0.0, 0.35, 0.95), 50.0),
        ("gwagon_studio_side.png", (8.6, -0.1, 1.30), (0.0, 0.0, 0.98), 42.0),
        ("gwagon_studio_rear34.png", (-4.6, -6.4, 1.60), (0.0, -0.2, 0.95), 50.0),
    ]
    files = []
    timing = {}
    for fname, loc, target, lens in views:
        _aim(cam, loc, target, lens)
        scene.render.filepath = os.path.join(out_dir, fname)
        t = time.time()
        bpy.ops.render.render(write_still=True)
        timing[fname] = round(time.time() - t, 2)
        files.append(fname)
    return files, timing


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------
def parse_args(argv):
    p = argparse.ArgumentParser(description="Build VEH_GWAGON_01 blockout")
    p.add_argument("--out", default="build/vehicle/VEH_GWAGON_01_blockout.blend")
    p.add_argument("--render", default="", help="Directory for studio preview PNGs")
    p.add_argument("--samples", type=int, default=32)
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
    from gwagon_blockout import LENGTH, WIDTH, HEIGHT, build_gwagon  # late import: avoids a circular import
    root = build_gwagon()
    bpy.context.view_layer.update()
    m = measure(root)
    print("GWAGON_MEASURE", json.dumps(m))

    # scale check against QUALITY_STANDARDS S-02 (tolerance 2 cm on the blockout)
    exp = {"length": LENGTH, "width": WIDTH, "height": HEIGHT}
    got = {"length": m["size_m"][1], "width": m["size_m"][0], "height": m["size_m"][2]}
    scale_ok = all(abs(got[k] - exp[k]) <= 0.02 for k in exp)
    print("GWAGON_SCALE_CHECK", "PASS" if scale_ok else "FAIL", exp, got)

    result = {"asset_id": "VEH_GWAGON_01", "measure": m, "scale_ok": scale_ok,
              "expected_m": exp, "build_seconds": round(time.time() - t0, 2)}

    if args.render:
        files, timing = render_previews(args.render, args.samples, res)
        result["previews"] = files
        result["preview_seconds"] = timing
        print("GWAGON_PREVIEWS", json.dumps(timing))

    if not args.no_save:
        out = os.path.abspath(args.out)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=out)
        with open(os.path.splitext(out)[0] + ".json", "w") as fh:
            json.dump(result, fh, indent=2)
        print("GWAGON_SAVED", out)
    print("GWAGON_BUILD_OK", json.dumps({"scale_ok": scale_ok,
                                         "triangles": m["triangles"]}))
    return 0 if scale_ok else 1


if __name__ == "__main__":
    sys.exit(main())
