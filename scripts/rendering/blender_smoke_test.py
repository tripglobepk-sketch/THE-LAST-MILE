#!/usr/bin/env python3
"""THE LAST MILE — headless Blender smoke test and render cost probe.

Run inside Blender:

    blender -b --factory-startup --python-exit-code 1 \
        --python scripts/rendering/blender_smoke_test.py -- \
        --scene smoke --label smoke_160x90_s8 --width 160 --height 90 --samples 8

Two scenes:

  smoke     Technical acceptance test (Mission 1, Phase 3): new scene, cube,
            camera, light, Cycles, CPU, tiny resolution, save a PNG.
  corridor  Render-cost probe (Mission 1, Phase 4): a light-weight stand-in for
            the BLACKPINE CORRIDOR (road plane, instanced low-poly conifers,
            ground, rocks, fog volume, car proxy, headlights). It is NOT a film
            shot and NOT a look reference. It only gives a cost signal for
            Cycles CPU at a given resolution and sample count.

The script writes <out-dir>/<label>.png and <out-dir>/<label>.json, prints a
machine-readable result line, and exits non-zero if any check fails.
"""

import argparse
import json
import math
import os
import platform
import resource
import sys
import time

import bpy


def parse_args():
    argv = sys.argv
    argv = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser(description="THE LAST MILE Blender smoke test")
    p.add_argument("--scene", choices=["smoke", "corridor"], default="smoke")
    p.add_argument("--label", default="smoke")
    p.add_argument("--out-dir", default="renders/smoke")
    p.add_argument("--width", type=int, default=160)
    p.add_argument("--height", type=int, default=90)
    p.add_argument("--samples", type=int, default=8)
    p.add_argument("--denoise", type=int, default=1, help="1 = OpenImageDenoise, 0 = off")
    p.add_argument("--seed", type=int, default=7)
    p.add_argument("--threads", type=int, default=0, help="0 = Blender auto (all cores)")
    p.add_argument("--timeout", type=int, default=0, help="seconds; 0 = no limit")
    p.add_argument("--min-bytes", type=int, default=100)
    return p.parse_args(argv)


def reset_scene():
    """Start from a completely empty scene and file."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = "SMOKE"
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    return scene


def look_at(obj, target):
    direction = obj.location - target
    obj.rotation_euler = direction.to_track_quat("Z", "Y").to_euler()


def add_smoke_scene(scene):
    """Minimal acceptance scene: cube, camera, light."""
    bpy.ops.mesh.primitive_cube_add(size=2.0, location=(0.0, 0.0, 1.0))
    cube = bpy.context.active_object
    cube.name = "SMOKE_Cube"

    mat = bpy.data.materials.new("MAT_Smoke_Grey")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.55, 0.58, 0.62, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.45
    cube.data.materials.append(mat)

    bpy.ops.object.light_add(type="AREA", location=(3.0, -3.0, 5.0))
    light = bpy.context.active_object
    light.name = "SMOKE_Light"
    light.data.energy = 800.0
    light.data.size = 3.0
    look_at(light, cube.location)

    bpy.ops.object.camera_add(location=(5.2, -5.2, 3.6))
    cam = bpy.context.active_object
    cam.name = "SMOKE_Camera"
    cam.data.lens = 35.0
    look_at(cam, cube.location)
    scene.camera = cam

    # dark ground so the render is not transparent/empty
    bpy.ops.mesh.primitive_plane_add(size=40.0, location=(0.0, 0.0, 0.0))
    plane = bpy.context.active_object
    plane.name = "SMOKE_Floor"
    fmat = bpy.data.materials.new("MAT_Smoke_Floor")
    fmat.use_nodes = True
    fmat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.05, 0.05, 0.06, 1.0)
    plane.data.materials.append(fmat)

    world = bpy.data.worlds.new("WORLD_SMOKE")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.01, 0.012, 0.02, 1.0)
        bg.inputs["Strength"].default_value = 1.0


def add_corridor_scene(scene):
    """Cost probe: stand-in for the BLACKPINE CORRIDOR, not a film shot."""
    import random
    rng = random.Random(42)

    # --- road + ground ------------------------------------------------
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, 120.0, 0.0))
    road = bpy.context.active_object
    road.name = "ENV_HWY_ROAD_PROBE"
    road.scale = (9.0, 260.0, 1.0)
    rmat = bpy.data.materials.new("MAT_Asphalt_Probe")
    rmat.use_nodes = True
    bsdf = rmat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (0.03, 0.03, 0.035, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.22
    road.data.materials.append(rmat)

    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, 120.0, -0.05))
    ground = bpy.context.active_object
    ground.name = "ENV_GROUND_PROBE"
    ground.scale = (300.0, 400.0, 1.0)
    gmat = bpy.data.materials.new("MAT_Ground_Probe")
    gmat.use_nodes = True
    gmat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.02, 0.022, 0.02, 1.0)
    gmat.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.7
    ground.data.materials.append(gmat)

    # --- one low-poly conifer, instanced 260 times ---------------------
    bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=2.2, depth=18.0, location=(0.0, 0.0, 9.0))
    tree = bpy.context.active_object
    tree.name = "ENV_TREE_PROBE_SRC"
    tmat = bpy.data.materials.new("MAT_Needle_Probe")
    tmat.use_nodes = True
    tmat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.012, 0.03, 0.015, 1.0)
    tmat.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.6
    tree.data.materials.append(tmat)
    tree.hide_render = True
    tree.hide_viewport = True

    tree_col = bpy.data.collections.new("COL_ENV_FOREST_PROBE")
    scene.collection.children.link(tree_col)
    for i in range(260):
        side = -1.0 if i % 2 == 0 else 1.0
        y = 8.0 + i * 1.0
        x = side * (7.0 + rng.random() * 28.0)
        obj = bpy.data.objects.new("ENV_TREE_PROBE_%03d" % i, tree.data)
        obj.location = (x, y, 0.0)
        s = 0.7 + rng.random() * 0.8
        obj.scale = (s, s, s * (0.8 + rng.random() * 0.6))
        tree_col.objects.link(obj)

    # --- rocks near the verge ------------------------------------------
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.5, location=(0.0, 0.0, -50.0))
    rock_src = bpy.context.active_object
    rock_src.name = "ENV_ROCK_PROBE_SRC"
    rock_src.hide_render = True
    rock_col = bpy.data.collections.new("COL_ENV_ROCKS_PROBE")
    scene.collection.children.link(rock_col)
    for i in range(40):
        obj = bpy.data.objects.new("ENV_ROCK_PROBE_%02d" % i, rock_src.data)
        obj.location = (rng.choice([-1, 1]) * (5.0 + rng.random() * 3.0), 6.0 + rng.random() * 120.0, 0.15)
        s = 0.2 + rng.random() * 0.8
        obj.scale = (s, s * 0.8, s * 0.6)
        rock_col.objects.link(obj)

    # --- car proxy ------------------------------------------------------
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 26.0, 0.95))
    body = bpy.context.active_object
    body.name = "VEH_GWAGON_01_PROXY_Body"
    body.scale = (1.95, 4.87, 1.75)
    bmat = bpy.data.materials.new("MAT_GWagon_Paint_Black_Probe")
    bmat.use_nodes = True
    bb = bmat.node_tree.nodes["Principled BSDF"]
    bb.inputs["Base Color"].default_value = (0.01, 0.01, 0.012, 1.0)
    bb.inputs["Roughness"].default_value = 0.12
    bb.inputs["Metallic"].default_value = 0.6
    body.data.materials.append(bmat)

    # --- fog volume -----------------------------------------------------
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 90.0, 10.0))
    fog = bpy.context.active_object
    fog.name = "FX_FOG_PROBE"
    fog.scale = (120.0, 200.0, 22.0)
    fmat = bpy.data.materials.new("MAT_Fog_Probe")
    fmat.use_nodes = True
    nt = fmat.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL":
            nt.nodes.remove(n)
    out = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0]
    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (0.75, 0.8, 0.9, 1.0)
    vol.inputs["Density"].default_value = 0.012
    vol.inputs["Anisotropy"].default_value = 0.3
    nt.links.new(vol.outputs["Volume"], out.inputs["Volume"])
    fog.data.materials.append(fmat)

    # --- lights: cool sky fill + two headlight spots --------------------
    bpy.ops.object.light_add(type="AREA", location=(0.0, 60.0, 30.0))
    sky = bpy.context.active_object
    sky.name = "LGT_SKY_PROBE"
    sky.data.energy = 900.0
    sky.data.size = 60.0
    sky.data.color = (0.55, 0.7, 1.0)
    sky.rotation_euler = (0.0, 0.0, 0.0)

    for side, name in ((-0.62, "L_L"), (0.62, "L_R")):
        bpy.ops.object.light_add(type="SPOT", location=(side, 28.7, 0.8))
        hl = bpy.context.active_object
        hl.name = "LGT_HEADLIGHT_PROBE_" + name
        hl.data.energy = 2200.0
        hl.data.spot_size = math.radians(55.0)
        hl.data.spot_blend = 0.4
        hl.data.color = (0.92, 0.96, 1.0)
        hl.rotation_euler = (math.radians(84.0), 0.0, 0.0)
        if side > 0:
            hl.rotation_euler[2] = math.radians(-4.0)
        else:
            hl.rotation_euler[2] = math.radians(4.0)

    # --- camera: low, behind the car, looking down the road -------------
    bpy.ops.object.camera_add(location=(1.2, 14.0, 1.4))
    cam = bpy.context.active_object
    cam.name = "CAM_PROBE"
    cam.data.lens = 32.0
    cam.rotation_euler = (math.radians(86.0), 0.0, math.radians(-2.0))
    scene.camera = cam

    world = bpy.data.worlds.new("WORLD_CORRIDOR_PROBE")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.005, 0.008, 0.018, 1.0)
        bg.inputs["Strength"].default_value = 1.0


def configure_render(scene, args):
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = args.samples
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.03
    scene.cycles.adaptive_min_samples = min(16, max(1, args.samples))
    scene.cycles.seed = args.seed
    scene.cycles.use_denoising = bool(args.denoise)
    if args.denoise:
        scene.cycles.denoiser = "OPENIMAGEDENOISE"
        # keep denoise input passes simple on CPU
        scene.cycles.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    scene.cycles.max_bounces = 6
    scene.cycles.diffuse_bounces = 3
    scene.cycles.glossy_bounces = 3
    scene.cycles.transmission_bounces = 2
    scene.cycles.volume_bounces = 1
    scene.cycles.transparent_max_bounces = 4
    scene.cycles.use_persistent_data = False

    scene.render.resolution_x = args.width
    scene.render.resolution_y = args.height
    scene.render.resolution_percentage = 100
    scene.render.pixel_aspect_x = 1.0
    scene.render.pixel_aspect_y = 1.0
    scene.render.fps = 24
    scene.render.fps_base = 1.0
    scene.render.film_transparent = False
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.color_depth = "8"
    scene.render.image_settings.compression = 30
    scene.render.threads_mode = "AUTO" if args.threads == 0 else "FIXED"
    if args.threads:
        scene.render.threads = args.threads
    scene.render.use_motion_blur = False
    scene.view_settings.view_transform = "AgX"


def image_stats(path):
    """Load the PNG back and report size plus a few pixel statistics."""
    import numpy as np

    img = bpy.data.images.load(path, check_existing=False)
    try:
        w, h = img.size[0], img.size[1]
        px = np.empty(w * h * img.channels, dtype=np.float32)
        img.pixels.foreach_get(px)
        rgb = px.reshape(-1, img.channels)[:, :3]
        lum = 0.2126 * rgb[:, 0] + 0.7152 * rgb[:, 1] + 0.0722 * rgb[:, 2]
        return {
            "width": int(w),
            "height": int(h),
            "channels": int(img.channels),
            "mean_luminance": float(lum.mean()),
            "std_luminance": float(lum.std()),
            "max_luminance": float(lum.max()),
            "not_black": bool(lum.max() > 0.02),
            "not_flat": bool(lum.std() > 0.005),
        }
    finally:
        bpy.data.images.remove(img)


def main():
    args = parse_args()
    t_script_start = time.time()
    out_dir = os.path.abspath(args.out_dir)
    os.makedirs(out_dir, exist_ok=True)
    out_png = os.path.join(out_dir, args.label + ".png")
    out_json = os.path.join(out_dir, args.label + ".json")

    result = {
        "label": args.label,
        "scene": args.scene,
        "blender_version": bpy.app.version_string,
        "blender_build_hash": bpy.app.build_hash.decode() if isinstance(bpy.app.build_hash, bytes) else str(bpy.app.build_hash),
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "device": "CPU",
        "engine": "CYCLES",
        "width": args.width,
        "height": args.height,
        "samples": args.samples,
        "adaptive_threshold": 0.03,
        "adaptive_min_samples": min(16, max(1, args.samples)),
        "denoise": bool(args.denoise),
        "denoiser": "OPENIMAGEDENOISE" if args.denoise else None,
        "seed": args.seed,
        "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "ok": False,
    }

    try:
        scene = reset_scene()
        if args.scene == "smoke":
            add_smoke_scene(scene)
        else:
            add_corridor_scene(scene)

        configure_render(scene, args)

        # sanity: the render settings we depend on are really set
        assert scene.render.engine == "CYCLES", "engine is not CYCLES"
        assert scene.cycles.device == "CPU", "device is not CPU"
        assert scene.camera is not None, "no active camera"

        scene.render.filepath = out_png
        t0 = time.time()
        bpy.ops.render.render(write_still=True)
        render_seconds = time.time() - t0

        if not os.path.isfile(out_png):
            raise RuntimeError("render finished but no image was written: %s" % out_png)
        size = os.path.getsize(out_png)
        if size < args.min_bytes:
            raise RuntimeError("output image too small: %d bytes" % size)

        stats = image_stats(out_png)
        if stats["width"] != args.width or stats["height"] != args.height:
            raise RuntimeError("unexpected image size %dx%d" % (stats["width"], stats["height"]))
        if args.scene == "smoke" and not stats["not_black"]:
            raise RuntimeError("smoke image is black (max luminance %.4f)" % stats["max_luminance"])

        peak_kb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        result.update(
            {
                "render_seconds": round(render_seconds, 3),
                "total_script_seconds": round(time.time() - t_script_start, 3),
                "peak_rss_mb": round(peak_kb / 1024.0, 1),
                "cpu_count_visible": os.cpu_count(),
                "output_png": out_png,
                "output_bytes": size,
                "image": stats,
                "ok": True,
            }
        )
        with open(out_json, "w", encoding="utf-8") as fh:
            json.dump(result, fh, indent=2)
        print("SMOKE_RESULT " + json.dumps(result, sort_keys=True))
        print("SMOKE_TEST_OK %s %.2fs %dx%d %dspp" % (args.label, render_seconds, args.width, args.height, args.samples))
    except Exception as exc:  # noqa: BLE001 - we must always write a failure record
        result["error"] = "%s: %s" % (type(exc).__name__, exc)
        result["total_script_seconds"] = round(time.time() - t_script_start, 3)
        try:
            with open(out_json, "w", encoding="utf-8") as fh:
                json.dump(result, fh, indent=2)
        except OSError:
            pass
        print("SMOKE_RESULT " + json.dumps(result, sort_keys=True))
        print("SMOKE_TEST_FAILED " + result["error"], file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
