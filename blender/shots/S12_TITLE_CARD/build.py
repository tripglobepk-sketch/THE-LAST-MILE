#!/usr/bin/env python3
"""THE LAST MILE — build the S12_TITLE_CARD blockout scene.

Run inside Blender 4.2:

    blender -b --factory-startup --python-exit-code 1 \
        --python blender/shots/S12_TITLE_CARD/build.py -- \
        --out build/shots/S12_TITLE_CARD.blend

What this builds (blockout, not final art):
  * the road, verge and sealed portal cut into a rock face, placed by road
    station through the shared world helper (no hard-coded world coordinates)
  * a rubble pile across the portal, a rock face above it, a drifting fog volume
  * a dawn sky, a soft sky light, a faint red tail-light seep and one small
    amber eye glint in the portal shadow
  * the locked-off camera CAM_S12_A at station 1165 with a 0.3 m push-in
  * timeline markers from shot.json

It does not load any hero asset, does not simulate, and does not render.
The build is deterministic: same script, same file, same objects.
"""

import argparse
import json
import math
import os
import random
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
WORLD_DIR = os.path.join(REPO_ROOT, "scripts", "scene_generation")
if WORLD_DIR not in sys.path:
    sys.path.insert(0, WORLD_DIR)

import world_helper  # noqa: E402

SHOT_ID = "S12_TITLE_CARD"
SCENE_NAME = "SHOT_" + SHOT_ID
FRAME_START = 1897
FRAME_END = 2016
FPS = 24
SEED = 1212

CAM_STATION = 1165.0
CAM_LATERAL = 4.0
CAM_HEIGHT = 1.6
AIM_STATION = 1200.0
AIM_HEIGHT = 3.0
LENS_MM = 50.0
PUSH_IN_M = 0.3

PORTAL_STATION = world_helper.PORTAL_STATION
ROAD_HALF_WIDTH = world_helper.ASPHALT_WIDTH / 2.0


def parse_args():
    argv = sys.argv
    argv = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser(description="Build SHOT_S12_TITLE_CARD")
    p.add_argument("--out", default="build/shots/S12_TITLE_CARD.blend")
    p.add_argument("--manifest", default=None)
    p.add_argument("--shot-json", default=os.path.join(HERE, "shot.json"))
    return p.parse_args(argv)


# ---------------------------------------------------------------------------
# scene helpers
# ---------------------------------------------------------------------------
def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = SCENE_NAME
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    scene.render.fps = FPS
    scene.render.fps_base = 1.0
    scene.frame_start = FRAME_START
    scene.frame_end = FRAME_END
    scene.frame_set(FRAME_START)
    return scene


def collection(scene, name):
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
        scene.collection.children.link(col)
    return col


def link_only(obj, col):
    """Link an object to one collection only."""
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)


def material(name, color, roughness=0.6, metallic=0.0):
    mat = bpy.data.materials.get(name)
    if mat is not None:
        return mat
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf is not None:
        bsdf.inputs["Base Color"].default_value = (color[0], color[1], color[2], 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = metallic
    return mat


def emission_material(name, color, strength):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    for node in list(nt.nodes):
        if node.type != "OUTPUT_MATERIAL":
            nt.nodes.remove(node)
    out = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0]
    emit = nt.nodes.new("ShaderNodeEmission")
    emit.inputs["Color"].default_value = (color[0], color[1], color[2], 1.0)
    emit.inputs["Strength"].default_value = strength
    nt.links.new(emit.outputs["Emission"], out.inputs["Surface"])
    return mat


def look_at(obj, target):
    """Point an object's -Z axis at a world target."""
    from mathutils import Vector

    direction = Vector(obj.location) - Vector(target)
    obj.rotation_euler = direction.to_track_quat("Z", "Y").to_euler()


# ---------------------------------------------------------------------------
# geometry
# ---------------------------------------------------------------------------
def build_ribbon(scene, corridor, name, stations, lateral_center, half_width,
                 z_offset, mat, col):
    verts = []
    faces = []
    for s in stations:
        verts.append(corridor.point(s, lateral_center - half_width, z_offset))
        verts.append(corridor.point(s, lateral_center + half_width, z_offset))
    for i in range(len(stations) - 1):
        a = i * 2
        faces.append((a, a + 2, a + 3, a + 1))
    mesh = bpy.data.meshes.new(name + "_MESH")
    mesh.from_pydata(verts, [], faces)
    mesh.validate()
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    obj.data.materials.append(mat)
    return obj


def build_road(scene, corridor, col):
    stations = []
    s = 1080.0
    while s <= 1300.0:
        stations.append(s)
        s += 4.0
    if stations[-1] < 1300.0:
        stations.append(1300.0)

    asphalt = material("MAT_Asphalt_S12", (0.028, 0.03, 0.033), 0.32)
    gravel = material("MAT_Gravel_S12", (0.06, 0.058, 0.052), 0.85)

    road = build_ribbon(scene, corridor, "ENV_HWY_ROAD_S12", stations, 0.0,
                        ROAD_HALF_WIDTH, 0.0, asphalt, col)
    road["tlm_asset_id"] = "ENV_HWY_CORRIDOR_01"

    verge_centre = ROAD_HALF_WIDTH + world_helper.SHOULDER_WIDTH / 2.0
    for side, name in ((-1.0, "L"), (1.0, "R")):
        build_ribbon(scene, corridor, "ENV_HWY_VERGE_%s_S12" % name, stations,
                     side * verge_centre, world_helper.SHOULDER_WIDTH / 2.0,
                     -0.02, gravel, col)
    return road


def add_box(scene, col, name, size, location, heading_rad, mat, rotation_y=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    obj.rotation_euler = (0.0, rotation_y, heading_rad)
    obj.data.materials.append(mat)
    link_only(obj, col)
    return obj


def build_portal(scene, corridor, col):
    """Concrete portal frame, dark tunnel mouth and rock face above it."""
    frame = corridor.frame(PORTAL_STATION)
    heading = frame["heading_rad"]
    concrete = material("MAT_Concrete_S12", (0.24, 0.235, 0.22), 0.75)
    rock = material("MAT_Rock_S12", (0.11, 0.115, 0.115), 0.9)
    dark = material("MAT_Portal_Dark_S12", (0.006, 0.006, 0.007), 0.95)

    made = []
    # dark tunnel mouth, recessed behind the portal plane
    mouth = add_box(scene, col, "ENV_PORTAL_MOUTH_S12", (11.0, 2.0, 6.0),
                    corridor.point(PORTAL_STATION + 3.0, 0.0, 3.0), heading, dark)
    mouth["tlm_asset_id"] = "ENV_TUNNEL_01"
    made.append(mouth.name)

    # portal frame: two jambs and a lintel
    for side, name in ((-1, "L"), (1, "R")):
        jamb = add_box(scene, col, "ENV_PORTAL_JAMB_%s_S12" % name, (1.2, 2.4, 6.6),
                       corridor.point(PORTAL_STATION, side * 6.1, 3.3), heading, concrete)
        jamb["tlm_asset_id"] = "ENV_TUNNEL_01"
        made.append(jamb.name)
    lintel = add_box(scene, col, "ENV_PORTAL_LINTEL_S12", (13.4, 2.4, 1.3),
                     corridor.point(PORTAL_STATION, 0.0, 7.0), heading, concrete)
    lintel["tlm_asset_id"] = "ENV_TUNNEL_01"
    made.append(lintel.name)

    # rock face above and beside the portal (the hillside the rockfall came from)
    face = add_box(scene, col, "ENV_ROCKFACE_S12", (46.0, 6.0, 22.0),
                   corridor.point(PORTAL_STATION + 5.0, 0.0, 14.0), heading, rock)
    face["tlm_asset_id"] = "ENV_HILLSIDE_01"
    made.append(face.name)
    return made


def build_rubble(scene, corridor, col):
    """Sealed portal rubble: a deterministic pile of convex boxes."""
    rng = random.Random(SEED)
    rock = material("MAT_Rubble_S12", (0.15, 0.142, 0.13), 0.88)
    heading = corridor.frame(PORTAL_STATION)["heading_rad"]
    made = []
    for i in range(26):
        # pile widens and lowers away from the portal
        lateral = rng.uniform(-5.6, 5.6)
        depth = rng.uniform(0.0, 5.5)
        big = 1.0 - depth / 6.0
        sx = rng.uniform(0.7, 2.4) * (0.5 + big)
        sy = rng.uniform(0.7, 2.0)
        sz = rng.uniform(0.6, 1.9) * (0.4 + big)
        height = sz / 2.0 + rng.uniform(0.0, 1.6) * big
        loc = corridor.point(PORTAL_STATION - depth, lateral, height)
        obj = add_box(scene, col, "FX_RUBBLE_S12_%02d" % i, (sx, sy, sz), loc,
                      heading + rng.uniform(-0.5, 0.5), rock,
                      rotation_y=rng.uniform(-0.25, 0.25))
        made.append(obj.name)

    # one faint red seep at a gap in the rock (tail lights far inside the tunnel)
    glow = emission_material("MAT_Taillight_Seep_S12", (0.7, 0.045, 0.03), 4.0)
    seam = add_box(scene, col, "FX_TAILLIGHT_SEEP_S12", (0.5, 0.25, 0.12),
                   corridor.point(PORTAL_STATION - 1.2, 1.9, 1.05), heading, glow)
    made.append(seam.name)

    # one small amber eye glint on the left side of the portal shadow
    eye_mat = emission_material("MAT_Eye_Glint_S12", (1.0, 0.45, 0.08), 12.0)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.035,
                                        location=corridor.point(PORTAL_STATION + 0.6, -3.1, 3.2))
    eye = bpy.context.active_object
    eye.name = "FX_EYE_GLINT_S12"
    eye.data.materials.append(eye_mat)
    link_only(eye, col)
    made.append(eye.name)
    return made


def build_fog(scene, corridor, col):
    """Drifting fog volume over the road in front of the portal."""
    fog_mat = bpy.data.materials.new("MAT_Fog_S12")
    fog_mat.use_nodes = True
    nt = fog_mat.node_tree
    for node in list(nt.nodes):
        if node.type != "OUTPUT_MATERIAL":
            nt.nodes.remove(node)
    out = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0]
    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (0.7, 0.76, 0.86, 1.0)
    vol.inputs["Density"].default_value = 0.018
    vol.inputs["Anisotropy"].default_value = 0.35
    nt.links.new(vol.outputs["Volume"], out.inputs["Volume"])

    loc = corridor.point(PORTAL_STATION - 12.0, 0.0, 3.0)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    fog = bpy.context.active_object
    fog.name = "FX_FOG_S12"
    fog.scale = (44.0, 30.0, 9.0)
    fog.data.materials.append(fog_mat)
    link_only(fog, col)
    return fog


def build_lighting(scene, corridor, col):
    # dawn sky: one sun behind the portal (back light on the fog) plus a big
    # soft area light so the rock face and rubble read as mid-tones, not black
    bpy.ops.object.light_add(type="SUN", location=corridor.point(PORTAL_STATION + 20.0, -30.0, 45.0))
    sun = bpy.context.active_object
    sun.name = "LGT_DAWN_SUN_S12"
    sun.data.energy = 2.5
    sun.data.angle = math.radians(8.0)
    sun.data.color = (0.62, 0.72, 1.0)
    look_at(sun, corridor.point(PORTAL_STATION - 10.0, 0.0, 1.0))
    link_only(sun, col)

    sky_loc = corridor.point(PORTAL_STATION - 25.0, -14.0, 22.0)
    bpy.ops.object.light_add(type="AREA", location=sky_loc)
    sky = bpy.context.active_object
    sky.name = "LGT_DAWN_SKY_S12"
    sky.data.energy = 9000.0
    sky.data.size = 45.0
    sky.data.color = (0.55, 0.68, 1.0)
    look_at(sky, corridor.point(PORTAL_STATION - 6.0, 0.0, 2.0))
    link_only(sky, col)

    # weak cold fill from the camera side so the rubble pile is not lost
    fill_loc = corridor.point(CAM_STATION - 6.0, 12.0, 8.0)
    bpy.ops.object.light_add(type="AREA", location=fill_loc)
    fill = bpy.context.active_object
    fill.name = "LGT_DAWN_FILL_S12"
    fill.data.energy = 900.0
    fill.data.size = 18.0
    fill.data.color = (0.6, 0.68, 0.85)
    look_at(fill, corridor.point(PORTAL_STATION - 4.0, 0.0, 2.0))
    link_only(fill, col)

    world = bpy.data.worlds.new("WORLD_DAWN_S12")
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg is not None:
        bg.inputs["Color"].default_value = (0.09, 0.12, 0.18, 1.0)
        bg.inputs["Strength"].default_value = 1.0
    scene.world = world
    return [sun.name, sky.name, fill.name]


def build_camera(scene, corridor, col):
    start = corridor.world(CAM_STATION, CAM_LATERAL, CAM_HEIGHT)
    aim = corridor.world(AIM_STATION, 0.0, AIM_HEIGHT)
    bpy.ops.object.camera_add(location=(start["x"], start["y"], start["z"]))
    cam = bpy.context.active_object
    cam.name = "CAM_S12_A"
    cam.data.lens = LENS_MM
    cam.data.sensor_width = 36.0
    cam.data.clip_start = 0.1
    cam.data.clip_end = 500.0
    look_at(cam, (aim["x"], aim["y"], aim["z"]))
    link_only(cam, col)
    scene.camera = cam

    # slow push-in: move 0.3 m toward the portal over the whole shot
    fr = corridor.frame(CAM_STATION)
    tx, ty, _ = fr["tangent"]
    cam.keyframe_insert(data_path="location", frame=FRAME_START)
    cam.location = (start["x"] + tx * PUSH_IN_M, start["y"] + ty * PUSH_IN_M, start["z"])
    cam.keyframe_insert(data_path="location", frame=FRAME_END)
    for fc in cam.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    return cam


def configure_render(scene):
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 96
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.02
    scene.cycles.adaptive_min_samples = 16
    scene.cycles.seed = SEED
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.cycles.max_bounces = 6
    scene.cycles.volume_bounces = 1
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.color_depth = "16"
    scene.render.image_settings.compression = 30
    scene.render.film_transparent = False
    scene.view_settings.view_transform = "AgX"
    scene.render.filepath = "//frames/S12_TITLE_CARD_"


def build_markers(scene, shot):
    scene.timeline_markers.clear()
    for name, frame in sorted(shot.get("markers", {}).items(), key=lambda kv: kv[1]):
        marker = scene.timeline_markers.new(name, frame=int(frame))
        marker.select = False


def main():
    args = parse_args()
    corridor = world_helper.CORRIDOR
    shot = {}
    if os.path.isfile(args.shot_json):
        with open(args.shot_json, encoding="utf-8") as fh:
            shot = json.load(fh)

    scene = reset_scene()
    configure_render(scene)

    road = build_road(scene, corridor, collection(scene, "COL_ENV_HWY"))
    portal = build_portal(scene, corridor, collection(scene, "COL_ENV_PORTAL"))
    rubble = build_rubble(scene, corridor, collection(scene, "COL_FX_RUBBLE"))
    fog = build_fog(scene, corridor, collection(scene, "COL_FX_FOG"))
    lights = build_lighting(scene, corridor, collection(scene, "COL_LGT"))
    cam = build_camera(scene, corridor, collection(scene, "COL_CAM"))
    build_markers(scene, shot)

    scene["tlm_shot_id"] = SHOT_ID
    scene["tlm_tier"] = "C"
    scene["tlm_build_script"] = os.path.relpath(os.path.abspath(__file__), REPO_ROOT)

    out = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=out, check_existing=False)

    manifest = {
        "schema": "tlm-build-manifest/1",
        "shot_id": SHOT_ID,
        "scene": scene.name,
        "blend": out,
        "blend_bytes": os.path.getsize(out),
        "blender_version": bpy.app.version_string,
        "frames": {"start": scene.frame_start, "end": scene.frame_end, "fps": scene.render.fps},
        "resolution": [scene.render.resolution_x, scene.render.resolution_y],
        "camera": cam.name,
        "lens_mm": cam.data.lens,
        "objects": {
            "total": len(bpy.data.objects),
            "meshes": len([o for o in bpy.data.objects if o.type == "MESH"]),
            "lights": len([o for o in bpy.data.objects if o.type == "LIGHT"]),
            "cameras": len([o for o in bpy.data.objects if o.type == "CAMERA"]),
            "road": road.name,
            "portal": portal,
            "rubble": len(rubble),
            "fog": fog.name,
        },
        "markers": {m.name: m.frame for m in scene.timeline_markers},
        "status": "blockout",
    }
    manifest_path = args.manifest or os.path.join(os.path.dirname(out), SHOT_ID + "_build.json")
    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2)
    print("SHOT_BUILD_OK %s %d bytes %d objects" % (out, manifest["blend_bytes"], manifest["objects"]["total"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
