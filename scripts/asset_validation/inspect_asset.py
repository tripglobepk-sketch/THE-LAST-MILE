#!/usr/bin/env python3
"""THE LAST MILE — inspect a downloaded asset inside Blender 4.2.

Opens a .blend, or imports a .glb/.gltf/.fbx/.obj, and reports what the file
actually contains, so an asset can be judged from facts instead of a preview
image.

    blender -b --factory-startup --python-exit-code 1 \
        --python scripts/asset_validation/inspect_asset.py -- \
        --file /path/to/asset.glb --asset-id CHAR_WANDERER_01 \
        --out docs/asset_research/inspect_CHAR_WANDERER_01.json

Reported: object counts by type, triangle count, material and image count,
armatures and bone counts, actions and their frame ranges, shape keys, bounding
box size in metres, unit scale assumptions and any missing external files.

Exit code is non-zero when the file cannot be read or contains no mesh.
"""

import argparse
import json
import os
import sys

import bpy


def parse_args():
    argv = sys.argv
    argv = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--file", required=True)
    p.add_argument("--asset-id", default="")
    p.add_argument("--out", default="")
    p.add_argument("--scale-to-height", type=float, default=0.0,
                   help="optional expected height in metres (report only, no change)")
    return p.parse_args(argv)


def import_file(path):
    ext = os.path.splitext(path)[1].lower()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if ext == ".blend":
        bpy.ops.wm.open_mainfile(filepath=path)
        return "blend"
    if ext in (".glb", ".gltf"):
        bpy.ops.import_scene.gltf(filepath=path)
        return "gltf"
    if ext == ".fbx":
        bpy.ops.import_scene.fbx(filepath=path)
        return "fbx"
    if ext == ".obj":
        bpy.ops.wm.obj_import(filepath=path)
        return "obj"
    raise RuntimeError("unsupported file extension: %s" % ext)


def count_triangles():
    total = 0
    for obj in bpy.data.objects:
        if obj.type != "MESH":
            continue
        mesh = obj.data
        mesh.calc_loop_triangles()
        total += len(mesh.loop_triangles)
    return total


def bounds():
    """World-space bounding box of all mesh objects, in Blender units."""
    import mathutils

    lo = [float("inf")] * 3
    hi = [float("-inf")] * 3
    found = False
    for obj in bpy.data.objects:
        if obj.type != "MESH" or not obj.data.vertices:
            continue
        found = True
        mw = obj.matrix_world
        for corner in obj.bound_box:
            v = mw @ mathutils.Vector(corner)
            for i in range(3):
                lo[i] = min(lo[i], v[i])
                hi[i] = max(hi[i], v[i])
    if not found:
        return None
    return {
        "min": [round(v, 4) for v in lo],
        "max": [round(v, 4) for v in hi],
        "size_xyz_m": [round(hi[i] - lo[i], 4) for i in range(3)],
        "height_m": round(hi[2] - lo[2], 4),
        "footprint_m": [round(hi[0] - lo[0], 4), round(hi[1] - lo[1], 4)],
    }


def missing_files():
    missing = []
    for img in bpy.data.images:
        if img.source == "FILE" and img.filepath:
            path = bpy.path.abspath(img.filepath)
            if path and not os.path.exists(path):
                missing.append(img.filepath)
    for lib in bpy.data.libraries:
        path = bpy.path.abspath(lib.filepath)
        if path and not os.path.exists(path):
            missing.append(lib.filepath)
    return missing


def main():
    args = parse_args()
    path = os.path.abspath(args.file)
    report = {
        "schema": "tlm-asset-inspection/1",
        "asset_id": args.asset_id,
        "file": path,
        "file_bytes": os.path.getsize(path) if os.path.exists(path) else 0,
        "blender_version": bpy.app.version_string,
        "ok": False,
    }
    try:
        if not os.path.exists(path):
            raise RuntimeError("file not found: %s" % path)
        loader = import_file(path)
        report["loader"] = loader

        objs = list(bpy.data.objects)
        by_type = {}
        for o in objs:
            by_type[o.type] = by_type.get(o.type, 0) + 1

        armatures = []
        for arm in bpy.data.armatures:
            armatures.append({"name": arm.name, "bones": len(arm.bones)})

        actions = []
        for act in bpy.data.actions:
            fr = act.frame_range
            actions.append({"name": act.name, "frames": [round(fr[0], 1), round(fr[1], 1)],
                            "fcurves": len(act.fcurves)})

        shape_keys = {}
        for obj in objs:
            if obj.type == "MESH" and obj.data.shape_keys:
                shape_keys[obj.name] = [kb.name for kb in obj.data.shape_keys.key_blocks]

        scene = bpy.context.scene
        report.update({
            "object_count": len(objs),
            "objects_by_type": by_type,
            "mesh_count": by_type.get("MESH", 0),
            "triangles": count_triangles(),
            "materials": len(bpy.data.materials),
            "images": len([i for i in bpy.data.images if i.source == "FILE"]),
            "image_names": [i.name for i in bpy.data.images if i.source == "FILE"][:20],
            "armatures": armatures,
            "bone_count_total": sum(a["bones"] for a in armatures),
            "actions": actions,
            "shape_keys": shape_keys,
            "bounds": bounds(),
            "missing_external_files": missing_files(),
            "scene_unit_system": scene.unit_settings.system,
            "scene_unit_scale": scene.unit_settings.scale_length,
            "scene_fps": scene.render.fps,
        })
        if report["mesh_count"] == 0:
            raise RuntimeError("no mesh objects found in the file")
        report["ok"] = True
    except Exception as exc:  # noqa: BLE001
        report["error"] = "%s: %s" % (type(exc).__name__, exc)
        print("INSPECT_FAILED " + report["error"], file=sys.stderr)

    if args.out:
        out = os.path.abspath(args.out)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2)
        print("INSPECT_REPORT " + out)
    print("INSPECT_RESULT " + json.dumps(report, sort_keys=True))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
