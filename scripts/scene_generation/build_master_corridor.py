#!/usr/bin/env python3
"""THE LAST MILE — build the MASTER_BLACKPINE_CORRIDOR layout scene.

Run inside Blender 4.2:

    blender -b --factory-startup --python-exit-code 1 \
        --python scripts/scene_generation/build_master_corridor.py -- \
        --out build/layout/MASTER_BLACKPINE_CORRIDOR.blend

Produces:
  * the road centreline curve `ENV_HWY_SPLINE_01`
  * the asphalt ribbon mesh `ENV_HWY_ROAD_01` (two lanes + edge strips)
  * gravel verge ribbons `ENV_HWY_VERGE_L/R`
  * station markers `REF_STATION_<NNNN>` every 50 m
  * a placeholder tunnel portal block at station 1200 (S11/S12 need the real one later)
  * a world layout manifest JSON beside the .blend

It does not build environment dressing (forest, props, lighting). Those come in
the environment builds (D2-11). This is the shared coordinate frame only.
"""

import argparse
import json
import math
import os
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import world_helper  # noqa: E402


def parse_args():
    argv = sys.argv
    argv = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--out", default="build/layout/MASTER_BLACKPINE_CORRIDOR.blend")
    p.add_argument("--curve-step", type=float, default=4.0, help="centreline sample spacing (m)")
    p.add_argument("--station-every", type=float, default=50.0)
    p.add_argument("--manifest", default=None)
    return p.parse_args(argv)


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = "MASTER_BLACKPINE_CORRIDOR"
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    scene.render.fps = 24
    scene.render.fps_base = 1.0
    return scene


def collection(scene, name):
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
        scene.collection.children.link(col)
    return col


def build_centreline(scene, corridor, step):
    """Poly curve along the road centreline, 0.2 m above the asphalt."""
    stations = []
    s = corridor.start
    while s <= corridor.end:
        stations.append(s)
        s += step
    if stations[-1] < corridor.end:
        stations.append(corridor.end)

    points = [corridor.point(s, 0.0, 0.2) for s in stations]

    curve = bpy.data.curves.new("ENV_HWY_SPLINE_01", type="CURVE")
    curve.dimensions = "3D"
    curve.resolution_u = 6
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for i, (x, y, z) in enumerate(points):
        spline.points[i].co = (x, y, z, 1.0)
    obj = bpy.data.objects.new("ENV_HWY_SPLINE_01", curve)
    collection(scene, "COL_ENV_HWY").objects.link(obj)
    obj["tlm_asset_id"] = "ENV_HWY_CORRIDOR_01"
    obj["road_station_start"] = float(corridor.start)
    obj["road_station_end"] = float(corridor.end)
    return obj, stations


def build_ribbon(scene, corridor, name, stations, lateral_center, half_width, z_offset, material):
    """Flat ribbon mesh at a lateral centre, quads between samples."""
    col = collection(scene, "COL_ENV_HWY")
    verts = []
    faces = []
    for s in stations:
        left = corridor.point(s, lateral_center - half_width, z_offset)
        right = corridor.point(s, lateral_center + half_width, z_offset)
        verts.extend([left, right])
    for i in range(len(stations) - 1):
        a = i * 2
        faces.append((a, a + 2, a + 3, a + 1))
    mesh = bpy.data.meshes.new(name + "_MESH")
    mesh.from_pydata(verts, [], faces)
    mesh.validate()
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    obj.data.materials.append(material)
    return obj


def simple_material(name, color, roughness, metallic=0.0):
    mat = bpy.data.materials.get(name)
    if mat:
        return mat
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = metallic
    mat["tlm_asset_id"] = "ENV_HWY_CORRIDOR_01"
    return mat


def build_station_markers(scene, corridor, every):
    col = collection(scene, "COL_REF_STATIONS")
    made = []
    s = corridor.start
    while s <= corridor.end + 1e-6:
        fr = corridor.frame(s)
        obj = bpy.data.objects.new("REF_STATION_%04d" % int(round(s)), None)
        obj.empty_display_type = "ARROWS"
        obj.empty_display_size = 2.0
        obj.location = fr["origin"]
        obj.rotation_euler = (0.0, 0.0, fr["heading_rad"])
        obj["road_station"] = float(s)
        obj["tlm_ref_only"] = True
        col.objects.link(obj)
        made.append(int(round(s)))
        s += every
    return made


def build_portal_placeholder(scene, corridor):
    """Block-out portal at the tunnel station. Real portal comes from ENV_TUNNEL_01."""
    col = collection(scene, "COL_ENV_TUNNEL")
    fr = corridor.frame(world_helper.PORTAL_STATION)
    x, y, z = fr["origin"]
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(x, y, z + 6.0))
    rock = bpy.context.active_object
    rock.name = "ENV_TUNNEL_01_Placeholder"
    rock.scale = (40.0, 12.0, 6.0)
    rock.rotation_euler = (0.0, 0.0, fr["heading_rad"])
    mat = simple_material("MAT_Rock_Placeholder", (0.05, 0.05, 0.05), 0.8)
    rock.data.materials.append(mat)
    for c in list(rock.users_collection):
        c.objects.unlink(rock)
    col.objects.link(rock)
    rock["road_station"] = world_helper.PORTAL_STATION
    rock["tlm_placeholder"] = True
    return rock


def main():
    args = parse_args()
    corridor = world_helper.RoadCorridor()
    scene = reset()

    centre, stations_src = build_centreline(scene, corridor, args.curve_step)
    # ribbon sampling: use the curve stations (a few metres) for a light mesh
    stations = []
    s = corridor.start
    while s <= corridor.end:
        stations.append(s)
        s += max(args.curve_step, 2.0)
    if stations[-1] < corridor.end:
        stations.append(corridor.end)

    asphalt = simple_material("MAT_Asphalt_Placeholder", (0.035, 0.035, 0.038), 0.55)
    gravel = simple_material("MAT_Gravel_Placeholder", (0.06, 0.055, 0.05), 0.85)

    road = build_ribbon(scene, corridor, "ENV_HWY_ROAD_01", stations, 0.0,
                        world_helper.ASPHALT_WIDTH / 2.0, 0.0, asphalt)
    road["tlm_asset_id"] = "ENV_HWY_CORRIDOR_01"

    verge_centre = world_helper.ASPHALT_WIDTH / 2.0 + world_helper.SHOULDER_WIDTH / 2.0
    verge_l = build_ribbon(scene, corridor, "ENV_HWY_VERGE_L", stations, -verge_centre,
                           world_helper.SHOULDER_WIDTH / 2.0, -0.02, gravel)
    verge_r = build_ribbon(scene, corridor, "ENV_HWY_VERGE_R", stations, verge_centre,
                           world_helper.SHOULDER_WIDTH / 2.0, -0.02, gravel)
    verge_l["tlm_asset_id"] = "ENV_HWY_CORRIDOR_01"
    verge_r["tlm_asset_id"] = "ENV_HWY_CORRIDOR_01"

    markers = build_station_markers(scene, corridor, args.station_every)
    portal = build_portal_placeholder(scene, corridor)

    # a camera so the file opens usefully
    bpy.ops.object.camera_add(location=corridor.point(700.0, 1.8, 1.6))
    cam = bpy.context.active_object
    cam.name = "CAM_MASTER_PREVIEW"
    fr = corridor.frame(700.0)
    cam.rotation_euler = (math.radians(88.0), 0.0, fr["heading_rad"] + math.radians(180.0))
    cam.data.lens = 32.0
    scene.camera = cam

    out = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=out, check_existing=False)

    manifest = {
        "schema": "tlm-world-layout/1",
        "scene": scene.name,
        "blender_version": bpy.app.version_string,
        "blend": out,
        "corridor": {
            "start_station": corridor.start,
            "end_station": corridor.end,
            "portal_station": world_helper.PORTAL_STATION,
            "lane_width": world_helper.LANE_WIDTH,
            "asphalt_width": world_helper.ASPHALT_WIDTH,
            "shoulder_width": world_helper.SHOULDER_WIDTH,
            "length_m": round(corridor.length(), 2),
        },
        "objects": {
            "centreline": centre.name,
            "road": road.name,
            "verge_left": verge_l.name,
            "verge_right": verge_r.name,
            "station_markers": len(markers),
            "portal_placeholder": portal.name,
        },
        "curvature_profile": [
            {"from": a, "to": b, "radius_m": r} for a, b, r in world_helper.CURVATURE_PROFILE
        ],
        "grade_profile": [
            {"from": a, "to": b, "grade": g} for a, b, g in world_helper.GRADE_PROFILE
        ],
        "station_markers": markers,
    }
    manifest_path = args.manifest or os.path.join(os.path.dirname(out), "world_layout.json")
    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2)
    print("WORLD_LAYOUT_OK %s" % manifest_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
