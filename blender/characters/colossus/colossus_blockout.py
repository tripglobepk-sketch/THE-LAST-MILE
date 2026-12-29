"""THE LAST MILE — CHAR_COLOSSUS_01 original creature blockout (Agent 1, T-007).

An original forest titan, built from a scripted skin-modifier skeleton:
massive shoulders and forelimbs, a small head set low between the shoulders,
a hunched knuckle-walking pose, bark plates, branch-like bone ridges and
faint amber eyes. Design intent: PROJECT_BIBLE.md 6.2, QUALITY_STANDARDS.md S-05/G-03.

Local frame: origin on the ground under the centre of the body, +Y forward
(the direction of travel of the chase), +Z up, +X to the creature's right.
1 BU = 1 m.

Headless run:

    blender -b --factory-startup --python blender/characters/colossus/colossus_blockout.py -- \
        --out build/characters/CHAR_COLOSSUS_01_blockout.blend \
        --render build/characters/previews --samples 24 --res 960x540

This is a BLOCKOUT for animatic, staging, scale and silhouette tests. It is
deterministic. No sculpt, fur or final detail: those come after the animatic
(QG-A) and the design sheet review (docs/cinematography/COLOSSUS_DESIGN_SHEET.md).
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

ROOT_NAME = "CHAR_COLOSSUS_01"

# Design targets (metres)
SHOULDER_HEIGHT_MIN = 16.0
SHOULDER_HEIGHT_MAX = 18.0
FORE_TRACK = 7.0        # centre-to-centre distance between the knuckles
BODY_LENGTH_MIN = 18.0
BODY_LENGTH_MAX = 26.0

# Skeleton: name -> (x, y, z, radius). +X is mirrored for the left side.
SPINE = [
    ("sacrum",   0.0, -5.0,  5.8, 2.2),
    ("waist",    0.0, -2.0,  8.4, 2.70),
    ("chest",    0.0,  1.0, 11.6, 3.50),
    ("hump",     0.0,  2.8, 14.9, 4.00),
    ("neckbase", 0.0,  5.2, 12.9, 2.35),
    ("headback", 0.0,  7.0, 11.2, 1.65),
    ("head",     0.0,  8.4, 10.2, 1.40),
    ("snout",    0.0,  9.5,  9.5, 0.92),
]
TAIL = [
    ("tail1", 0.0, -6.8, 4.6, 1.35),
    ("tail2", 0.0, -8.8, 2.8, 0.85),
    ("tail3", 0.0, -10.4, 1.1, 0.42),
]
ARM = [
    ("shoulder", 3.5, 2.9, 13.4, 2.85),
    ("upperarm", 5.1, 4.3, 10.8, 2.25),
    ("elbow",    5.3, 5.4,  8.2, 1.95),
    ("forearm",  4.4, 6.9,  4.6, 1.75),
    ("wrist",    3.7, 8.3,  1.8, 1.42),
    ("fist",     3.5, 8.9,  1.18, 1.24),
    ("knuckle",  3.5, 9.8,  0.68, 0.98),
]
LEG = [
    ("hip",   2.6, -3.4, 7.8, 2.75),
    ("thigh", 3.7, -1.8, 5.2, 2.45),
    ("knee",  3.5, -0.4, 3.4, 1.95),
    ("shin",  3.0, -2.3, 1.9, 1.50),
    ("hock",  3.0, -4.4, 1.0, 1.20),
    ("foot",  3.0, -2.8, 0.30, 1.12),
]


# --------------------------------------------------------------------------
# Materials
# --------------------------------------------------------------------------
def _new_mat(name):
    mat = bpy.data.materials.get(name)
    if mat is not None:
        return mat
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    return mat


def make_hide_material():
    """Charcoal hide with bark-plate breakup, wet sheen and fine bump.

    The same node names (TopColor, MidColor, BaseColor) are reused by the
    restyle pass. The material is procedural so it needs no textures (D-002).
    """
    mat = _new_mat("MAT_COLOSSUS_Hide_WetBark")
    nt = mat.node_tree
    nodes, links = nt.nodes, nt.links
    bsdf = nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = 0.62
    bsdf.inputs["Metallic"].default_value = 0.0
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.55
        bsdf.inputs["Coat Roughness"].default_value = 0.18

    coord = nodes.new("ShaderNodeTexCoord")
    # large-scale mottling (hide vs bark plates)
    n_big = nodes.new("ShaderNodeTexNoise")
    n_big.name = "Noise_Plates"
    n_big.inputs["Scale"].default_value = 0.22
    n_big.inputs["Detail"].default_value = 6.0
    n_big.inputs["Roughness"].default_value = 0.62
    links.new(coord.outputs["Object"], n_big.inputs["Vector"])
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.name = "ColorRamp_Plates"
    ramp.color_ramp.elements[0].position = 0.38
    ramp.color_ramp.elements[0].color = (0.016, 0.017, 0.018, 1.0)   # wet charcoal hide
    ramp.color_ramp.elements[1].position = 0.66
    ramp.color_ramp.elements[1].color = (0.070, 0.068, 0.060, 1.0)   # dry bark plate
    links.new(n_big.outputs["Fac"], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])

    # fine bark grain for the bump
    n_fine = nodes.new("ShaderNodeTexNoise")
    n_fine.name = "Noise_BarkGrain"
    n_fine.inputs["Scale"].default_value = 3.2
    n_fine.inputs["Detail"].default_value = 10.0
    n_fine.inputs["Roughness"].default_value = 0.72
    links.new(coord.outputs["Object"], n_fine.inputs["Vector"])
    # vertical stretch: bark ridges run down the limbs
    mapping = nodes.new("ShaderNodeMapping")
    mapping.inputs["Scale"].default_value = (1.0, 1.0, 0.28)
    links.new(coord.outputs["Object"], mapping.inputs["Vector"])
    links.new(mapping.outputs["Vector"], n_fine.inputs["Vector"])

    bump = nodes.new("ShaderNodeBump")
    bump.name = "Bump_Bark"
    bump.inputs["Strength"].default_value = 0.55
    bump.inputs["Distance"].default_value = 0.22
    links.new(n_fine.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    # roughness variation: wet sheen in the valleys, rougher bark on the plates
    r_ramp = nodes.new("ShaderNodeValToRGB")
    r_ramp.name = "ColorRamp_Roughness"
    r_ramp.color_ramp.elements[0].position = 0.30
    r_ramp.color_ramp.elements[0].color = (0.28, 0.28, 0.28, 1.0)
    r_ramp.color_ramp.elements[1].position = 0.72
    r_ramp.color_ramp.elements[1].color = (0.78, 0.78, 0.78, 1.0)
    links.new(n_big.outputs["Fac"], r_ramp.inputs["Fac"])
    links.new(r_ramp.outputs["Color"], bsdf.inputs["Roughness"])
    return mat


def make_bark_material():
    """Paler weathered bark/bone for the spine and shoulder ridges."""
    mat = _new_mat("MAT_COLOSSUS_BoneRidge")
    nt = mat.node_tree
    nodes, links = nt.nodes, nt.links
    bsdf = nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (0.085, 0.082, 0.070, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.58
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.4
        bsdf.inputs["Coat Roughness"].default_value = 0.22
    coord = nodes.new("ShaderNodeTexCoord")
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 1.6
    noise.inputs["Detail"].default_value = 8.0
    links.new(coord.outputs["Object"], noise.inputs["Vector"])
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.5
    bump.inputs["Distance"].default_value = 0.15
    links.new(noise.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def make_eye_material():
    mat = _new_mat("MAT_COLOSSUS_Eye_Amber")
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (0.9, 0.42, 0.05, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.08
    bsdf.inputs["Emission Color"].default_value = (1.0, 0.46, 0.06, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 14.0
    return mat


def make_moss_material():
    mat = _new_mat("MAT_COLOSSUS_MossLichen")
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (0.045, 0.075, 0.032, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.85
    return mat


# --------------------------------------------------------------------------
# Geometry helpers
# --------------------------------------------------------------------------
def add_cone(name, base_radius, height, loc, rot, mat, coll, parent, segments=10):
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=True, segments=segments,
                          radius1=base_radius, radius2=0.015, depth=height)
    # move the base to the origin (cone axis +Z), so loc is the base point
    bmesh.ops.translate(bm, vec=Vector((0.0, 0.0, height / 2.0)), verts=bm.verts)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.location = Vector(loc)
    obj.rotation_euler = rot
    obj.parent = parent
    coll.objects.link(obj)
    obj.data.materials.append(mat)
    for p in obj.data.polygons:
        p.use_smooth = True
    return obj


def build_skeleton_object(coll, parent):
    """Build the skin-modifier body from the SPINE, TAIL, ARM and LEG chains."""
    pts = []          # (name, x, y, z, r)
    edges = []        # pairs of indices
    index = {}

    def add(name, x, y, z, r):
        index[name] = len(pts)
        pts.append((name, x, y, z, r))

    for name, x, y, z, r in SPINE:
        add(name, x, y, z, r)
    for name, x, y, z, r in TAIL:
        add(name, x, y, z, r)
    for side, sx in (("R", 1.0), ("L", -1.0)):
        for name, x, y, z, r in ARM:
            add(name + "_" + side, sx * x, y, z, r)
        for name, x, y, z, r in LEG:
            add(name + "_" + side, sx * x, y, z, r)

    def chain(names):
        for a, b in zip(names[:-1], names[1:]):
            edges.append((index[a], index[b]))

    chain([n[0] for n in SPINE])
    chain(["sacrum", "tail1", "tail2", "tail3"])
    for side in ("R", "L"):
        chain(["hump", "shoulder_" + side, "upperarm_" + side, "elbow_" + side,
               "forearm_" + side, "wrist_" + side, "fist_" + side, "knuckle_" + side])
        chain(["sacrum", "hip_" + side, "thigh_" + side, "knee_" + side,
               "shin_" + side, "hock_" + side, "foot_" + side])

    mesh = bpy.data.meshes.new(ROOT_NAME + "_BodyMesh")
    mesh.from_pydata([(p[1], p[2], p[3]) for p in pts], edges, [])
    mesh.update()
    obj = bpy.data.objects.new(ROOT_NAME + "_Body", mesh)
    obj.parent = parent
    coll.objects.link(obj)

    skin = obj.modifiers.new("Skin", "SKIN")
    skin.use_smooth_shade = True
    skin.branch_smoothing = 0.60
    skin_data = obj.data.skin_vertices[0].data
    for i, p in enumerate(pts):
        r = float(p[4])
        skin_data[i].radius = (r, r)
        skin_data[i].use_root = (p[0] == "chest")
    sub = obj.modifiers.new("Subdivision", "SUBSURF")
    sub.levels = 2
    sub.render_levels = 2
    obj.data.materials.append(make_hide_material())
    for poly in obj.data.polygons:
        poly.use_smooth = True
    obj["anatomy"] = "skin-modifier skeleton; radii = design mass distribution"
    return obj


def build_ridges(coll, parent):
    """Branch-like bone ridges: spine sail, shoulder antlers, elbow spurs, brows."""
    bark = make_bark_material()
    moss = make_moss_material()
    ridges = []

    # (name, base xyz, height, base radius, tilt back in degrees, yaw in degrees)
    spine_sail = [
        ("SpineRidge_Hump",   (0.0, 2.8, 18.0), 3.8, 0.85, 28.0, 0.0),
        ("SpineRidge_Chest",  (0.0, 0.6, 14.5), 3.0, 0.72, 34.0, 0.0),
        ("SpineRidge_Waist",  (0.0, -1.6, 10.7), 2.4, 0.62, 40.0, 0.0),
        ("SpineRidge_Sacrum", (0.0, -4.4, 7.6), 1.9, 0.52, 46.0, 0.0),
        ("SpineRidge_Tail1",  (0.0, -6.6, 5.8), 1.3, 0.40, 52.0, 0.0),
    ]
    for name, loc, h, r, tilt, yaw in spine_sail:
        ridges.append(add_cone(name, r, h, loc, (math.radians(tilt), 0.0,
                                                 math.radians(yaw)), bark, coll, parent))

    # shoulder branches: a main branch and a side fork on each shoulder
    for side, sx in (("R", 1.0), ("L", -1.0)):
        ridges.append(add_cone("ShoulderBranch_Main_" + side, 0.70, 3.4,
                               (sx * 3.0, 2.4, 16.9),
                               (math.radians(24.0), math.radians(sx * -20.0), 0.0),
                               bark, coll, parent))
        ridges.append(add_cone("ShoulderBranch_Fork_" + side, 0.45, 2.3,
                               (sx * 4.1, 3.0, 16.2),
                               (math.radians(16.0), math.radians(sx * -42.0), 0.0),
                               bark, coll, parent))
        ridges.append(add_cone("ShoulderBranch_Rear_" + side, 0.42, 2.0,
                               (sx * 3.5, 1.0, 16.2),
                               (math.radians(44.0), math.radians(sx * -8.0), 0.0),
                               bark, coll, parent))
        # elbow spurs
        ridges.append(add_cone("ElbowSpur_" + side, 0.46, 1.9,
                               (sx * 6.0, 6.1, 8.6),
                               (math.radians(38.0), math.radians(sx * -34.0), 0.0),
                               bark, coll, parent))
        # brow ridges over the eyes
        ridges.append(add_cone("BrowRidge_" + side, 0.26, 0.95,
                               (sx * 0.80, 8.85, 11.45),
                               (math.radians(62.0), math.radians(sx * -16.0), 0.0),
                               bark, coll, parent))
        # hip spurs
        ridges.append(add_cone("HipSpur_" + side, 0.50, 1.6,
                               (sx * 3.3, -3.4, 9.8),
                               (math.radians(48.0), math.radians(sx * -24.0), 0.0),
                               bark, coll, parent))

    # moss/lichen clumps on the back of the hump (secondary detail placeholder)
    for i, (x, y, z, r) in enumerate([(-1.6, 1.4, 17.4, 0.75), (1.3, 0.6, 16.7, 0.62),
                                      (0.2, -1.6, 10.5, 0.52), (-2.2, 3.1, 16.5, 0.55)]):
        mesh = bpy.data.meshes.new("MossClump_%d" % i)
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r)
        bmesh.ops.scale(bm, vec=Vector((1.25, 1.1, 0.55)), verts=bm.verts)
        bm.to_mesh(mesh)
        bm.free()
        ob = bpy.data.objects.new("Colossus_MossClump_%d" % i, mesh)
        ob.location = Vector((x, y, z))
        ob.parent = parent
        coll.objects.link(ob)
        ob.data.materials.append(moss)
        for p in ob.data.polygons:
            p.use_smooth = True
        ridges.append(ob)
    return ridges


def build_face(coll, parent):
    """Eyes, teeth and jaw hint. Eyes are the only emissive element."""
    eye_mat = make_eye_material()
    bark = make_bark_material()
    out = []
    for side, sx in (("R", 1.0), ("L", -1.0)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.17,
                                             location=(sx * 0.84, 8.95, 10.72))
        eye = bpy.context.object
        eye.name = "COLOSSUS_Eye_" + side
        eye.parent = parent
        eye.data.materials.append(eye_mat)
        for p in eye.data.polygons:
            p.use_smooth = True
        for c in list(eye.users_collection):
            c.objects.unlink(eye)
        coll.objects.link(eye)
        out.append(eye)
        # teeth: a row of small fangs along the upper jaw line
        for k in range(5):
            t = -0.42 + k * 0.21
            tooth = add_cone("COLOSSUS_Fang_%s_%d" % (side, k), 0.075, 0.34,
                             (sx * (0.33 + abs(t) * 0.25), 9.95 - abs(t) * 0.55,
                              9.10), (math.radians(172.0), 0.0, 0.0), bark, coll, parent,
                             segments=6)
            out.append(tooth)
    return out


def build_colossus(collection=None, root_name=ROOT_NAME):
    scene = bpy.context.scene
    coll = collection or bpy.data.collections.get(root_name)
    if coll is None:
        coll = bpy.data.collections.new(root_name)
        scene.collection.children.link(coll)
    root = bpy.data.objects.new(root_name, None)
    root.empty_display_type = "ARROWS"
    root.empty_display_size = 2.0
    root["asset_id"] = "CHAR_COLOSSUS_01"
    root["design"] = "Original forest titan; knuckle-walk pose; blockout (Agent 1)"
    root["shoulder_height_target_m"] = "16-18"
    root["fore_track_m"] = FORE_TRACK
    coll.objects.link(root)

    body = build_skeleton_object(coll, root)
    ridges = build_ridges(coll, root)
    face = build_face(coll, root)
    return root, body, ridges, face


# --------------------------------------------------------------------------
# Measurement
# --------------------------------------------------------------------------
def measure(root, body):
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

    # shoulder height = top of the body skin around the shoulder zone (y 0..5 m)
    ev = body.evaluated_get(deps)
    me = ev.to_mesh()
    shoulder_top = max((ev.matrix_world @ v.co).z for v in me.vertices
                       if 0.0 <= (ev.matrix_world @ v.co).y <= 5.0)
    body_top = max((ev.matrix_world @ v.co).z for v in me.vertices)
    ev.to_mesh_clear()

    # fore track = distance between the two fist centres (from the skeleton)
    track = 2.0 * dict((n[0], n[1]) for n in ARM)["fist"]
    return {
        "min": [round(v, 3) for v in lo], "max": [round(v, 3) for v in hi],
        "size_m": [round(v, 3) for v in (hi - lo)],
        "shoulder_height_m": round(shoulder_top, 3),
        "body_top_m": round(body_top, 3),
        "fore_track_m": round(track, 3),
        "triangles": tris,
    }


def _descends_from(obj, root):
    p = obj
    while p is not None:
        if p == root:
            return True
        p = p.parent
    return False


# --------------------------------------------------------------------------
# Studio previews (silhouette + scale check; not a film frame)
# --------------------------------------------------------------------------
def studio_scene():
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.use_denoising = True
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"

    world = bpy.data.worlds.new("Studio_World")
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.020, 0.024, 0.030, 1.0)
    bg.inputs["Strength"].default_value = 0.45
    scene.world = world

    floor_mat = _new_mat("MAT_Studio_Floor")
    bsdf = floor_mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (0.035, 0.038, 0.042, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.35
    mesh = bpy.data.meshes.new("Studio_Floor")
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=80.0)
    bm.to_mesh(mesh)
    bm.free()
    floor = bpy.data.objects.new("Studio_Floor", mesh)
    scene.collection.objects.link(floor)
    floor.data.materials.append(floor_mat)

    def area(name, loc, energy, size, color=(1, 1, 1), target=(0, 1.0, 10.0)):
        data = bpy.data.lights.new(name, "AREA")
        data.energy = energy
        data.size = size
        data.color = color
        ob = bpy.data.objects.new(name, data)
        ob.location = Vector(loc)
        ob.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        scene.collection.objects.link(ob)

    # cold rim from behind (fog glow) + soft front fill, to read the silhouette
    area("Studio_Rim_Cold", (-16.0, -18.0, 24.0), 11000.0, 10.0, (0.62, 0.75, 1.0))
    area("Studio_Rim_Cold_R", (20.0, -12.0, 20.0), 6000.0, 9.0, (0.62, 0.75, 1.0))
    area("Studio_Fill", (18.0, 26.0, 8.0), 2600.0, 14.0, (1.0, 0.86, 0.72),
         target=(0, 2.0, 10.0))

    cam_data = bpy.data.cameras.new("Studio_Cam")
    cam = bpy.data.objects.new("Studio_Cam", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    return cam


def _aim(cam, loc, target, lens=35.0):
    cam.location = Vector(loc)
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens


def add_scale_reference(coll):
    """A 4.87 x 1.98 x 1.97 m box standing beside the left forelimb (scale cue)."""
    mat = _new_mat("MAT_ScaleRef_Gray")
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (0.55, 0.55, 0.55, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.5
    mesh = bpy.data.meshes.new("SCALE_REF_CAR_BLOCK")
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector((1.98, 4.87, 1.97)), verts=bm.verts)
    bm.to_mesh(mesh)
    bm.free()
    ob = bpy.data.objects.new("SCALE_REF_CAR_BLOCK", mesh)
    ob.location = Vector((-11.0, 6.0, 0.985))
    coll.objects.link(ob)
    ob.data.materials.append(mat)
    return ob


def render_previews(out_dir, samples=24, res=(960, 540)):
    os.makedirs(out_dir, exist_ok=True)
    scene = bpy.context.scene
    cam = studio_scene()
    ref = add_scale_reference(bpy.data.collections[ROOT_NAME])
    scene.cycles.samples = int(samples)
    scene.cycles.adaptive_threshold = 0.02
    scene.render.resolution_x, scene.render.resolution_y = res
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    views = [
        # low heroic front three-quarter: shows mass and the small low head
        ("colossus_studio_front34.png", (17.0, 31.0, 3.2), (0.0, 3.5, 9.8), 28.0),
        # side profile with the car-scale block for QG-B scale evidence
        ("colossus_studio_side_scale.png", (47.0, 2.0, 8.0), (-1.5, 1.5, 8.6), 30.0),
        # rear three-quarter: hump, spine sail, tail
        ("colossus_studio_rear34.png", (-18.0, -27.0, 7.0), (0.0, 1.0, 9.5), 28.0),
    ]
    timing = {}
    for fname, loc, target, lens in views:
        _aim(cam, loc, target, lens)
        scene.render.filepath = os.path.join(out_dir, fname)
        t = time.time()
        bpy.ops.render.render(write_still=True)
        timing[fname] = round(time.time() - t, 2)
    # remove the scale block so it never enters a saved shot scene
    mesh = ref.data
    bpy.data.objects.remove(ref, do_unlink=True)
    bpy.data.meshes.remove(mesh)
    return timing


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------
def parse_args(argv):
    p = argparse.ArgumentParser(description="Build CHAR_COLOSSUS_01 blockout")
    p.add_argument("--out", default="build/characters/CHAR_COLOSSUS_01_blockout.blend")
    p.add_argument("--render", default="")
    p.add_argument("--samples", type=int, default=24)
    p.add_argument("--res", default="960x540")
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
    root, body, _ridges, _face = build_colossus()
    bpy.context.view_layer.update()
    m = measure(root, body)
    print("COLOSSUS_MEASURE", json.dumps(m))

    sh_ok = SHOULDER_HEIGHT_MIN <= m["shoulder_height_m"] <= SHOULDER_HEIGHT_MAX
    track_ok = abs(m["fore_track_m"] - FORE_TRACK) <= 0.3
    len_ok = BODY_LENGTH_MIN <= m["size_m"][1] <= BODY_LENGTH_MAX
    checks = {"shoulder_height_ok": sh_ok, "fore_track_ok": track_ok,
              "body_length_ok": len_ok}
    ground_ok = -0.10 <= m["min"][2] <= 0.12
    checks["ground_contact_ok"] = ground_ok
    ok = all(checks.values())
    print("COLOSSUS_SCALE_CHECK", "PASS" if ok else "FAIL", json.dumps(checks))

    result = {"asset_id": "CHAR_COLOSSUS_01", "measure": m, "checks": checks,
              "scale_ok": ok, "build_seconds": round(time.time() - t0, 2)}
    if args.render:
        timing = render_previews(args.render, args.samples, res)
        result["previews"] = list(timing.keys())
        result["preview_seconds"] = timing
        print("COLOSSUS_PREVIEWS", json.dumps(timing))
    if not args.no_save:
        out = os.path.abspath(args.out)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=out)
        with open(os.path.splitext(out)[0] + ".json", "w") as fh:
            json.dump(result, fh, indent=2)
        print("COLOSSUS_SAVED", out)
    print("COLOSSUS_BUILD_OK", json.dumps({"scale_ok": ok, "triangles": m["triangles"]}))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
