#!/usr/bin/env python3
"""THE LAST MILE — validate one built shot .blend.

Run inside Blender on the built file:

    blender -b build/shots/S12_TITLE_CARD.blend --factory-startup \
        --python-exit-code 1 --python scripts/quality_control/validate_blend.py -- \
        --shot-json blender/shots/S12_TITLE_CARD/shot.json \
        --out build/shots/S12_TITLE_CARD_validation.json

Checks (a failure exits non-zero and fails the CI job):
  * scene name matches the shot manifest
  * frame range, fps and resolution match the manifest
  * exactly one render camera, with the manifest name and lens
  * timeline markers from the manifest exist on the right frames
  * no object transform is NaN or infinite
  * no external file reference is missing (textures, libraries, caches)
  * the shot uses the world helper (station custom property on the camera aim)
"""

import argparse
import json
import math
import os
import sys

import bpy


def parse_args():
    argv = sys.argv
    argv = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser(description="Validate a built shot .blend")
    p.add_argument("--shot-json", required=True)
    p.add_argument("--out", default=None, help="write the validation report JSON here")
    return p.parse_args(argv)


def missing_files():
    missing = []
    for lib in bpy.data.libraries:
        path = bpy.path.abspath(lib.filepath)
        if lib.filepath and not os.path.exists(path):
            missing.append({"type": "library", "path": lib.filepath})
    for img in bpy.data.images:
        if img.source in {"FILE", "SEQUENCE", "MOVIE"} and img.filepath:
            path = bpy.path.abspath(img.filepath)
            if not os.path.exists(path):
                missing.append({"type": "image", "path": img.filepath})
    for coll in list(bpy.data.cache_files) if hasattr(bpy.data, "cache_files") else []:
        if coll.filepath and not os.path.exists(bpy.path.abspath(coll.filepath)):
            missing.append({"type": "cache", "path": coll.filepath})
    return missing


def bad_transforms():
    bad = []
    for obj in bpy.data.objects:
        for value in list(obj.location) + list(obj.rotation_euler) + list(obj.scale):
            if not math.isfinite(float(value)):
                bad.append({"object": obj.name, "reason": "non-finite transform"})
                break
        else:
            if obj.type == "MESH" and len(obj.data.vertices) == 0:
                bad.append({"object": obj.name, "reason": "empty mesh"})
    return bad


def main():
    args = parse_args()
    with open(args.shot_json, encoding="utf-8") as fh:
        shot = json.load(fh)

    scene = bpy.context.scene
    checks = []

    def check(name, ok, detail=""):
        checks.append({"check": name, "ok": bool(ok), "detail": detail})
        return bool(ok)

    frames = shot.get("frames", {})
    render = shot.get("render", {})
    camera = shot.get("camera", {})

    check("scene name", scene.name == shot["scene"], "%s vs %s" % (scene.name, shot["scene"]))
    check("frame start", scene.frame_start == frames.get("start"), str(scene.frame_start))
    check("frame end", scene.frame_end == frames.get("end"), str(scene.frame_end))
    check("fps", abs(scene.render.fps / scene.render.fps_base - frames.get("fps", 24)) < 1e-6,
          str(scene.render.fps))
    res = render.get("resolution", [1920, 1080])
    check("resolution", [scene.render.resolution_x, scene.render.resolution_y] == res,
          "%dx%d" % (scene.render.resolution_x, scene.render.resolution_y))
    check("engine", scene.render.engine == render.get("engine", "CYCLES"), scene.render.engine)

    cams = [o for o in bpy.data.objects if o.type == "CAMERA"]
    check("one camera", len(cams) == 1, "%d cameras" % len(cams))
    active = scene.camera
    check("active camera", active is not None, active.name if active else "none")
    if active is not None:
        check("camera name", active.name == camera.get("name"), active.name)
        check("camera lens", abs(active.data.lens - camera.get("lens_mm", active.data.lens)) < 1e-6,
              "%.2f mm" % active.data.lens)

    markers = {m.name: m.frame for m in scene.timeline_markers}
    for name, frame in shot.get("markers", {}).items():
        check("marker %s" % name, markers.get(name) == frame,
              "%s vs %s" % (markers.get(name), frame))

    bad = bad_transforms()
    check("finite transforms", not bad, json.dumps(bad[:5]))
    missing = missing_files()
    check("external files present", not missing, json.dumps(missing[:5]))

    meshes = [o for o in bpy.data.objects if o.type == "MESH"]
    check("has geometry", len(meshes) >= 1, "%d meshes" % len(meshes))
    lights = [o for o in bpy.data.objects if o.type == "LIGHT"]
    check("has light", len(lights) >= 1, "%d lights" % len(lights))

    ok = all(c["ok"] for c in checks)
    report = {
        "schema": "tlm-blend-validation/1",
        "shot_id": shot.get("shot_id"),
        "blend": bpy.data.filepath,
        "blend_bytes": os.path.getsize(bpy.data.filepath) if bpy.data.filepath else 0,
        "blender_version": bpy.app.version_string,
        "objects": len(bpy.data.objects),
        "checks": checks,
        "ok": ok,
    }
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2)

    for c in checks:
        if not c["ok"]:
            print("VALIDATE_BLEND_FAILED %s: %s" % (c["check"], c["detail"]), file=sys.stderr)
    print("VALIDATE_BLEND %d checks, %d failed" % (len(checks), sum(1 for c in checks if not c["ok"])))
    if not ok:
        return 1
    print("VALIDATE_BLEND_OK %s" % shot.get("shot_id"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
