#!/usr/bin/env python3
"""THE LAST MILE — S12_TITLE_CARD look-dev scene (Agent 2).

Builds a look-dev version of S12 on the BLACKPINE CORRIDOR and renders ONE
still frame (or a small frame range) at the settings given on the command line.
It is a look test, not the shot build: `build.py` stays the blockout contract.

    blender -b --factory-startup --python-exit-code 1 \
        --python blender/shots/S12_TITLE_CARD/lookdev.py -- \
        --out build/shots/S12_TITLE_CARD_lookdev.blend \
        --render build/shots/previews/S12_lookdev.png --res 640x360 --samples 16

What it adds over the blockout (all CC0 or procedural, no login):
  * wet asphalt from Poly Haven `asphalt_02` maps + puddle mask (corridor kit)
  * concrete portal with `concrete_wall_004` maps, wing walls, dark mouth
  * rock hillside with `rock_face_03` maps, a cut for the road, tunnel trench
  * Poly Haven `boulder_01` rockfall: big blocks in the mouth, spill on the road
  * conifers, reflector posts, lane markings, gravel verge
  * pre-dawn sky gradient, world fog, low ground mist, low sun, soft sky light
  * rain streaks, faint red seep at a rock gap, one amber eye glint
  * AgX Medium High Contrast, compositor bloom, 50 mm f/4 camera at station 1165

Inputs that are NOT in git (fetched by Agent 2 scripts):
  assets/textures/TEX_ASPHALT_02/asphalt_02_{diff,nor_gl,rough}_2k.jpg
  assets/textures/TEX_CONCRETE_WALL_04/concrete_wall_004_{diff,nor_gl,rough}_2k.jpg
  assets/textures/TEX_ROCK_FACE_03/rock_face_03_{diff,nor_gl,rough}_2k.jpg
  build/assets/ENV_ROCK_BOULDER_01/boulder_01_2k.blend (+ its 3 maps)
"""
from __future__ import annotations

import argparse
import json
import math
import os
import random
import sys
import time

import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
for p in (os.path.join(REPO_ROOT, "blender", "environment", "corridor_kit"),
          os.path.join(REPO_ROOT, "scripts", "scene_generation")):
    if p not in sys.path:
        sys.path.insert(0, p)

import corridor_kit as kit  # noqa: E402  (Agent 1 kit, read-only use)
import world_helper  # noqa: E402

SHOT_ID = "S12_TITLE_CARD"
SCENE_NAME = "SHOT_" + SHOT_ID
FRAME_START = 1897
FRAME_END = 2016
SEED = 1212
FPS = 24

CAM_STATION = 1165.0
CAM_LATERAL = 4.0
CAM_HEIGHT = 1.6
AIM_STATION = 1200.0
AIM_HEIGHT = 4.4
LENS_MM = 50.0
PUSH_IN_M = 0.3

PORTAL_STATION = world_helper.PORTAL_STATION
ROAD_HALF_WIDTH = world_helper.ASPHALT_WIDTH / 2.0

TEX_DIR = os.path.join(REPO_ROOT, "assets", "textures")
TEX_ASPHALT = os.path.join(TEX_DIR, "TEX_ASPHALT_02")
TEX_CONCRETE = os.path.join(TEX_DIR, "TEX_CONCRETE_WALL_04")
TEX_ROCK = os.path.join(TEX_DIR, "TEX_ROCK_FACE_03")
BOULDER_DIR = os.path.join(REPO_ROOT, "build", "assets", "ENV_ROCK_BOULDER_01")
BOULDER_BLEND = os.path.join(BOULDER_DIR, "boulder_01_2k.blend")


# ---------------------------------------------------------------------------
# arguments
# ---------------------------------------------------------------------------
def parse_args():
    argv = sys.argv
    argv = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser(description="S12_TITLE_CARD look-dev build")
    p.add_argument("--out", default="build/shots/S12_TITLE_CARD_lookdev.blend")
    p.add_argument("--render", default="")
    p.add_argument("--res", default="640x360")
    p.add_argument("--samples", type=int, default=16)
    p.add_argument("--exposure", type=float, default=2.1)
    p.add_argument("--fog", type=float, default=0.0075)
    p.add_argument("--sun", type=float, default=9.0)
    p.add_argument("--sky", type=float, default=3000.0)
    p.add_argument("--rain", type=int, default=700)
    p.add_argument("--frame", type=int, default=FRAME_START)
    p.add_argument("--no-bloom", action="store_true")
    p.add_argument("--no-save", action="store_true")
    p.add_argument("--shot-json", default=os.path.join(HERE, "shot.json"))
    return p.parse_args(argv)


# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------
def clamp(v, lo, hi):
    return lo if v < lo else hi if v > hi else v


def _hash2(ix, iy, seed=0):
    n = (ix * 374761393 + iy * 668265263 + seed * 362437) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0


def vnoise(x, y, seed=0):
    ix, iy = math.floor(x), math.floor(y)
    fx, fy = x - ix, y - iy
    fx = fx * fx * (3.0 - 2.0 * fx)
    fy = fy * fy * (3.0 - 2.0 * fy)
    a = _hash2(ix, iy, seed)
    b = _hash2(ix + 1, iy, seed)
    c = _hash2(ix, iy + 1, seed)
    d = _hash2(ix + 1, iy + 1, seed)
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def fbm(x, y, octaves=4, seed=0):
    s, amp, norm = 0.0, 1.0, 0.0
    for o in range(octaves):
        s += amp * vnoise(x, y, seed + o * 17)
        norm += amp
        x *= 2.03
        y *= 2.03
        amp *= 0.5
    return s / norm


# ---------------------------------------------------------------------------
# materials
# ---------------------------------------------------------------------------
def _new_mat(name):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    return mat


def pbr_material(name, tex_dir, prefix, repeat_m=4.0, tint=(1.0, 1.0, 1.0),
                 rough_mul=1.0, rough_add=0.0, normal_strength=1.2,
                 coat=0.0, coat_rough=0.1, coord="OBJECT", darken=1.0,
                 uv_scale=1.0, grime=0.0, grime_streaks=True):
    """Image-based PBR material: diffuse x tint, rough scaled, normal map."""
    mat = _new_mat(name)
    nt = mat.node_tree
    nodes, links = nt.nodes, nt.links
    bsdf = nodes["Principled BSDF"]

    tc = nodes.new("ShaderNodeTexCoord")
    mp = nodes.new("ShaderNodeMapping")
    links.new(tc.outputs["UV" if coord == "UV" else "Object"], mp.inputs["Vector"])
    if coord == "UV":
        mp.inputs["Scale"].default_value = (uv_scale, uv_scale, uv_scale)
    else:
        s = 1.0 / repeat_m
        mp.inputs["Scale"].default_value = (s, s, s)

    def tex(suffix, non_color, y):
        node = nodes.new("ShaderNodeTexImage")
        path = os.path.join(tex_dir, prefix + suffix)
        if os.path.exists(path):
            node.image = bpy.data.images.load(path, check_existing=True)
            if non_color:
                node.image.colorspace_settings.name = "Non-Color"
        else:
            print("LOOKDEV WARN: texture missing:", path)
        node.location = (-800, y)
        links.new(mp.outputs["Vector"], node.inputs["Vector"])
        return node

    diff = tex("_diff_2k.jpg", False, 320)
    rough = tex("_rough_2k.jpg", True, 20)
    nor = tex("_nor_gl_2k.jpg", True, -280)

    # base colour: diffuse * tint * darken
    mix = nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "MULTIPLY"
    mix.inputs["Factor"].default_value = 1.0
    links.new(diff.outputs["Color"], mix.inputs["A"])
    mix.inputs["B"].default_value = (tint[0] * darken, tint[1] * darken, tint[2] * darken, 1.0)
    color_out = mix.outputs["Result"]

    if grime > 0.0:
        # vertical dirt streaks and blotches, stretched along Z (up the wall)
        gmap = nodes.new("ShaderNodeMapping")
        links.new(tc.outputs["UV" if coord == "UV" else "Object"], gmap.inputs["Vector"])
        gmap.inputs["Scale"].default_value = (0.42, 0.42, 0.075) if grime_streaks else (0.17, 0.17, 0.17)
        gnoise = nodes.new("ShaderNodeTexNoise")
        gnoise.inputs["Scale"].default_value = 1.0
        gnoise.inputs["Detail"].default_value = 7.0
        gnoise.inputs["Roughness"].default_value = 0.68
        links.new(gmap.outputs["Vector"], gnoise.inputs["Vector"])
        gramp = nodes.new("ShaderNodeValToRGB")
        gramp.color_ramp.elements[0].position = 0.30
        gramp.color_ramp.elements[0].color = (1.0 - grime, 1.0 - grime, 1.0 - grime, 1.0)
        gramp.color_ramp.elements[1].position = 0.62
        gramp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
        links.new(gnoise.outputs["Fac"], gramp.inputs["Fac"])
        gmul = nodes.new("ShaderNodeMix")
        gmul.data_type = "RGBA"
        gmul.blend_type = "MULTIPLY"
        gmul.inputs["Factor"].default_value = 1.0
        links.new(color_out, gmul.inputs["A"])
        links.new(gramp.outputs["Color"], gmul.inputs["B"])
        color_out = gmul.outputs["Result"]

    links.new(color_out, bsdf.inputs["Base Color"])

    # roughness: rough * mul + add, clamped
    rmul = nodes.new("ShaderNodeMath")
    rmul.operation = "MULTIPLY_ADD"
    rmul.use_clamp = True
    rmul.inputs[1].default_value = rough_mul
    rmul.inputs[2].default_value = rough_add
    links.new(rough.outputs["Color"], rmul.inputs[0])
    links.new(rmul.outputs["Value"], bsdf.inputs["Roughness"])

    nmap = nodes.new("ShaderNodeNormalMap")
    nmap.inputs["Strength"].default_value = normal_strength
    links.new(nor.outputs["Color"], nmap.inputs["Color"])
    links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])

    bsdf.inputs["Metallic"].default_value = 0.0
    if coat > 0.0 and "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = coat
        bsdf.inputs["Coat Roughness"].default_value = coat_rough
    return mat


def emission_material(name, color, strength):
    mat = _new_mat(name)
    nt = mat.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL":
            nt.nodes.remove(n)
    out = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0]
    emit = nt.nodes.new("ShaderNodeEmission")
    emit.inputs["Color"].default_value = (color[0], color[1], color[2], 1.0)
    emit.inputs["Strength"].default_value = strength
    nt.links.new(emit.outputs["Emission"], out.inputs["Surface"])
    return mat


def cloud_mist_material(name, density=0.012, color=(0.85, 0.88, 0.93)):
    """Low ground mist: Principled Volume with noise-modulated density."""
    mat = _new_mat(name)
    nt = mat.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL":
            nt.nodes.remove(n)
    out = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0]
    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (color[0], color[1], color[2], 1.0)
    vol.inputs["Anisotropy"].default_value = 0.35
    tc = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 0.22
    noise.inputs["Detail"].default_value = 4.0
    noise.inputs["Roughness"].default_value = 0.6
    nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.38
    ramp.color_ramp.elements[0].color = (0.0, 0.0, 0.0, 1.0)
    ramp.color_ramp.elements[1].position = 0.78
    ramp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = density
    nt.links.new(ramp.outputs["Color"], mul.inputs[0])
    nt.links.new(mul.outputs["Value"], vol.inputs["Density"])
    nt.links.new(vol.outputs["Volume"], out.inputs["Volume"])
    return mat


# ---------------------------------------------------------------------------
# geometry helpers
# ---------------------------------------------------------------------------
_CUBE_FACES = ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
               (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))


def make_box(name, size, center, col, mat, rot_euler=(0.0, 0.0, 0.0)):
    """Box whose mesh is real size in metres: object coords work as world scale."""
    hx, hy, hz = size[0] * 0.5, size[1] * 0.5, size[2] * 0.5
    verts = [(-hx, -hy, -hz), (hx, -hy, -hz), (hx, hy, -hz), (-hx, hy, -hz),
             (-hx, -hy, hz), (hx, -hy, hz), (hx, hy, hz), (-hx, hy, hz)]
    mesh = bpy.data.meshes.new(name + "_MESH")
    mesh.from_pydata(verts, [], _CUBE_FACES)
    mesh.validate()
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    obj.location = Vector(center)
    obj.rotation_euler = rot_euler
    col.objects.link(obj)
    obj.data.materials.append(mat)
    return obj


def make_box_between(name, p1, p2, thickness, height, col, mat, base_z=None):
    """Wall from ground point p1 to ground point p2 (world Vector xy)."""
    p1 = Vector(p1)
    p2 = Vector(p2)
    p1.z = 0.0
    p2.z = 0.0
    d = p2 - p1
    length = d.length
    mid = (p1 + p2) * 0.5
    z = (base_z if base_z is not None else 0.0) + height * 0.5
    rot = d.to_track_quat("Y", "Z").to_euler()
    return make_box(name, (thickness, length, height), (mid.x, mid.y, z), col, mat, rot)


def add_bevel(obj, width=0.05, segments=2):
    """Small bevel so concrete edges catch a highlight instead of a razor CG edge."""
    mod = obj.modifiers.new("Bevel", "BEVEL")
    mod.width = width
    mod.segments = segments
    mod.limit_method = "ANGLE"
    mod.angle_limit = math.radians(40.0)
    return obj


# ---------------------------------------------------------------------------
# hillside: a displaced rock face around the portal, with a ridge and trees
# ---------------------------------------------------------------------------
WALL_STATION = PORTAL_STATION + 1.55     # just behind the lintel back face
WALL_X0, WALL_X1, WALL_DX = -62.0, 62.0, 1.0
WALL_ROWS = 22
OPENING_LINTEL_TOP = 7.7


def ridge_height(x):
    """Top silhouette of the rock face: higher at the sides, dip at the portal."""
    return 8.2 + 0.045 * abs(x) + 1.5 * (fbm(x * 0.085, 5.0, 3, 21) - 0.5) * 2.0 \
        - 0.7 * math.exp(-(x / 8.0) ** 2) + 0.30 * math.sin(x * 0.63 + 1.2)


def wall_offset(x, z):
    """Station offset of the rock face (positive = back into the hill)."""
    lean = 0.20 * max(0.0, z - 0.4)
    rough = (fbm(x * 0.19, z * 0.24, 4, 5) - 0.5) * 3.2 \
        + (fbm(x * 0.80, z * 0.80, 3, 11) - 0.5) * 0.7 \
        + (fbm(x * 0.35, z * 0.06, 2, 29) - 0.5) * 0.9      # vertical strata
    ledge = 0.32 * math.sin(z * 1.05 + x * 0.11)
    return lean + rough * 0.8 + ledge


def build_hillside(col, mat_rock, c_trees):
    corridor = world_helper.CORRIDOR
    ncol = int(round((WALL_X1 - WALL_X0) / WALL_DX)) + 1
    verts, faces = [], []
    for i in range(ncol):
        x = WALL_X0 + i * WALL_DX
        z_bot = OPENING_LINTEL_TOP if abs(x) < 6.1 else 0.0
        z_top = max(ridge_height(x), z_bot + 1.5)
        for j in range(WALL_ROWS):
            t = j / (WALL_ROWS - 1)
            z = z_bot + (z_top - z_bot) * t
            st = WALL_STATION + wall_offset(x, z)
            p = Vector(corridor.point(st, x, z))
            verts.append((p.x, p.y, p.z))
    for i in range(ncol - 1):
        for j in range(WALL_ROWS - 1):
            a = i * WALL_ROWS + j
            faces.append((a, a + WALL_ROWS, a + WALL_ROWS + 1, a + 1))
    mesh = bpy.data.meshes.new("ENV_HILLSIDE_MESH")
    mesh.from_pydata(verts, [], faces)
    mesh.validate()
    mesh.update()
    for poly in mesh.polygons:
        poly.use_smooth = True
    obj = bpy.data.objects.new("ENV_HILLSIDE_S12", mesh)
    col.objects.link(obj)
    obj.data.materials.append(mat_rock)

    # the ridge is bare rock against the sky: the kit conifers read as
    # stacked cones at this distance, so they stay out of this shot
    return obj, 0


# ---------------------------------------------------------------------------
# rockfall from the Poly Haven boulder model
# ---------------------------------------------------------------------------
def load_boulder_library(lod="LOD1"):
    if not os.path.isfile(BOULDER_BLEND):
        raise RuntimeError("boulder model missing: %s (run scripts/asset_validation/fetch_free_assets.sh --only ENV_ROCK_BOULDER_01 --dest build/assets)" % BOULDER_BLEND)
    with bpy.data.libraries.load(BOULDER_BLEND, link=False) as (df, dt):
        name = [n for n in df.objects if n.endswith(lod)][0]
        dt.objects = [name]
        dt.materials = [m for m in df.materials if m.startswith("boulder_01")]
        dt.images = [i for i in df.images if i.startswith("boulder_01")]
    src = bpy.data.objects[name]
    for img in bpy.data.images:
        if img.source == "FILE" and img.name.startswith("boulder_01"):
            base = os.path.basename(bpy.path.abspath(img.filepath))
            for cand in (os.path.join(BOULDER_DIR, "textures", base),
                         os.path.join(BOULDER_DIR, base)):
                if os.path.exists(cand):
                    img.filepath = cand
                    break
            try:
                img.pack()
            except Exception as exc:  # noqa: BLE001
                print("LOOKDEV WARN: could not pack", img.name, exc)
    return src


def instance_rock(src, name, col, station, lateral, z_base, scale, rng, stretch=(1.0, 1.0, 1.0)):
    c = world_helper.CORRIDOR
    obj = bpy.data.objects.new(name, src.data)
    obj.location = Vector(c.point(station, lateral, 0.0))
    obj.location.z = z_base + 0.07 * scale * stretch[2]   # local bottom is about -0.07
    obj.scale = (scale * stretch[0] * rng.uniform(0.85, 1.15),
                 scale * stretch[1] * rng.uniform(0.85, 1.15),
                 scale * stretch[2] * rng.uniform(0.8, 1.1))
    obj.rotation_euler = (rng.uniform(-0.35, 0.35), rng.uniform(-0.35, 0.35),
                          rng.uniform(0.0, math.tau))
    col.objects.link(obj)
    return obj


def build_rockfall(col, col_small, rng):
    big = load_boulder_library("LOD1")
    small = load_boulder_library("LOD2")
    made = []
    # blocks filling the portal mouth (bottom row to the top), slightly leaky
    rows = [
        ([(-4.3, 0.0), (-2.5, 0.0), (-0.6, 0.0), (1.3, 0.0), (3.2, 0.0), (4.7, 0.0)], 0.15, 2.05),
        ([(-3.6, 0.0), (-1.4, 0.0), (0.8, 0.0), (2.9, 0.0), (4.5, 0.0)], 0.95, 1.95),
        ([(-2.6, 0.0), (-0.3, 0.0), (2.0, 0.0), (3.9, 0.0)], 1.85, 1.75),
        ([(-1.2, 0.0), (1.2, 0.0), (3.1, 0.0)], 2.75, 1.45),
        ([(0.3, 0.0), (2.0, 0.0)], 3.55, 1.05),
    ]
    k = 0
    for row, (items, z, sc) in enumerate(rows):
        for (lat, _u) in items:
            st = PORTAL_STATION - 0.9 - rng.uniform(0.0, 0.7) - row * 0.15
            obj = instance_rock(big, "FX_RUBBLE_S12_B%02d" % k, col, st, lat + rng.uniform(-0.3, 0.3),
                                z + rng.uniform(-0.08, 0.08), sc * rng.uniform(0.9, 1.1), rng,
                                stretch=(0.95, 1.25, 0.95))
            made.append(obj.name)
            k += 1
    # spill fan on the road: diagonal from the right of the mouth toward camera left
    spill = [(-4.2, 1.35, 0.0), (-3.3, 1.15, 0.0), (-2.3, 0.95, 0.0), (-1.2, 0.85, 0.0),
             (-0.2, 0.7, 0.0), (0.9, 0.75, 0.0), (2.0, 0.9, 0.0), (3.1, 1.2, 0.0), (4.3, 1.45, 0.0),
             (-2.8, 0.6, 0.0), (-0.8, 0.55, 0.0), (1.4, 0.5, 0.0)]
    for i, (lat, sc, _z) in enumerate(spill):
        st = 1198.4 - 0.9 * (abs(lat) ** 0.8) - rng.uniform(0.0, 1.4)
        obj = instance_rock(big, "FX_RUBBLE_S12_S%02d" % i, col, st, lat + rng.uniform(-0.35, 0.35),
                            rng.uniform(0.0, 0.08), sc * rng.uniform(0.75, 1.05), rng)
        made.append(obj.name)
    # small stones across the road toward the camera
    for i in range(26):
        lat = rng.uniform(-4.6, 5.0)
        st = rng.uniform(1186.5, 1198.2)
        sc = rng.uniform(0.10, 0.34) * (1.0 if st < 1196 else 1.5)
        obj = instance_rock(small, "FX_RUBBLE_S12_T%02d" % i, col_small, st, lat,
                            rng.uniform(-0.01, 0.02), sc, rng)
        made.append(obj.name)
    # No boulders stuck into the rock face: placed by station they floated in
    # front of the leaning face (seen in r7 at 1080p). The face stands alone
    # until there is a real scatter pass that follows the surface.
    return made


# ---------------------------------------------------------------------------
# world: pre-dawn gradient sky + fog volume
# ---------------------------------------------------------------------------
def build_dawn_world(scene, fog_density=0.0075, sky_strength=1.0):
    world = bpy.data.worlds.new("WORLD_Dawn_S12")
    world.use_nodes = True
    nt = world.node_tree
    nodes, links = nt.nodes, nt.links
    for n in list(nodes):
        nodes.remove(n)
    out = nodes.new("ShaderNodeOutputWorld")
    bg = nodes.new("ShaderNodeBackground")
    tc = nodes.new("ShaderNodeTexCoord")
    sep = nodes.new("ShaderNodeSeparateXYZ")
    mr = nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = -0.02
    mr.inputs["From Max"].default_value = 0.45
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.name = "ColorRamp_DawnSky"
    e = ramp.color_ramp.elements
    e[0].position = 0.0
    e[0].color = (0.92, 0.84, 0.76, 1.0)      # horizon: faint warm dawn band
    e[1].position = 1.0
    e[1].color = (0.060, 0.090, 0.155, 1.0)   # zenith
    cool = e.new(0.36)
    cool.color = (0.52, 0.58, 0.68, 1.0)      # cool blue-grey above the warm band
    mid = e.new(0.68)
    mid.color = (0.20, 0.26, 0.38, 1.0)
    links.new(tc.outputs["Generated"], sep.inputs["Vector"])
    links.new(sep.outputs["Z"], mr.inputs["Value"])
    links.new(mr.outputs["Result"], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = sky_strength
    links.new(bg.outputs["Background"], out.inputs["Surface"])

    vol = nodes.new("ShaderNodeVolumeScatter")
    vol.name = "Volume_Fog"
    vol.inputs["Color"].default_value = (0.80, 0.84, 0.91, 1.0)
    vol.inputs["Density"].default_value = fog_density
    vol.inputs["Anisotropy"].default_value = 0.55
    links.new(vol.outputs["Volume"], out.inputs["Volume"])
    scene.world = world
    return world


def add_lighting(scene, col, args):
    corridor = world_helper.CORRIDOR
    # low dawn sun from ahead-left (sky upper left of the composition)
    sky_pt = Vector(corridor.point(PORTAL_STATION + 4.0, -58.0, 17.0))
    tgt_pt = Vector(corridor.point(PORTAL_STATION - 8.0, 2.0, 2.0))
    light_dir = (tgt_pt - sky_pt).normalized()
    sun = kit.add_sun(scene, "LGT_DAWN_SUN_S12", strength=args.sun, color=(1.0, 0.87, 0.73),
                      rotation_deg=(0.0, 0.0, 0.0), angle_deg=7.0)
    sun.rotation_euler = light_dir.to_track_quat("-Z", "Y").to_euler()

    # big soft sky dome light above the road: cool, no visible source
    sky_loc = Vector(corridor.point(PORTAL_STATION - 22.0, 4.0, 26.0))
    sky_tgt = Vector(corridor.point(PORTAL_STATION - 12.0, 0.0, 2.0))
    d = bpy.data.lights.new("LGT_DAWN_SKY_S12", "AREA")
    d.energy = args.sky
    d.size = 50.0
    d.color = (0.76, 0.83, 0.96)
    ob = bpy.data.objects.new("LGT_DAWN_SKY_S12", d)
    ob.location = sky_loc
    ob.rotation_euler = (Vector(sky_tgt) - Vector(sky_loc)).to_track_quat("-Z", "Y").to_euler()
    col.objects.link(ob)

    # faint cool fill from the camera side so the rockfall front is not black
    fill_loc = Vector(corridor.point(CAM_STATION - 4.0, 13.0, 12.0))
    fill_tgt = Vector(corridor.point(PORTAL_STATION - 6.0, 0.0, 2.0))
    d2 = bpy.data.lights.new("LGT_DAWN_FILL_S12", "AREA")
    d2.energy = 320.0
    d2.size = 20.0
    d2.color = (0.62, 0.70, 0.86)
    ob2 = bpy.data.objects.new("LGT_DAWN_FILL_S12", d2)
    ob2.location = fill_loc
    ob2.rotation_euler = (Vector(fill_tgt) - Vector(fill_loc)).to_track_quat("-Z", "Y").to_euler()
    col.objects.link(ob2)
    return sun, ob, ob2


# ---------------------------------------------------------------------------
# build
# ---------------------------------------------------------------------------
def build_scene(args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = SCENE_NAME
    scene.render.fps = FPS
    scene.frame_start = FRAME_START
    scene.frame_end = FRAME_END
    scene.frame_set(args.frame)
    corridor = world_helper.CORRIDOR
    rng = random.Random(SEED)

    c_env = bpy.data.collections.new("COL_ENV"); scene.collection.children.link(c_env)
    c_portal = bpy.data.collections.new("COL_ENV_PORTAL"); scene.collection.children.link(c_portal)
    c_rubble = bpy.data.collections.new("COL_FX_RUBBLE"); scene.collection.children.link(c_rubble)
    c_fx = bpy.data.collections.new("COL_FX"); scene.collection.children.link(c_fx)
    c_lgt = bpy.data.collections.new("COL_LGT"); scene.collection.children.link(c_lgt)
    c_cam = bpy.data.collections.new("COL_CAM"); scene.collection.children.link(c_cam)

    # ---- road, verges, floor, markings, posts ----
    asphalt = kit.wet_asphalt_material(wetness=1.0, puddle_bias=0.04)
    road = kit.road_ribbon("ENV_HWY_ROAD_S12", 1120.0, 1214.0, 3.0, 0.0, ROAD_HALF_WIDTH, 0.0,
                           asphalt, c_env)
    gravel = kit.gravel_material()
    for sign, side in ((-1.0, "L"), (1.0, "R")):
        kit.road_ribbon("ENV_HWY_VERGE_%s_S12" % side, 1120.0, 1199.0, 3.0,
                        sign * (ROAD_HALF_WIDTH + 0.75), 0.75, -0.012, gravel, c_env)
    floor = kit.forest_floor_material()
    for sign, side in ((-1.0, "L"), (1.0, "R")):
        kit.road_ribbon("ENV_FOREST_FLOOR_%s_S12" % side, 1110.0, 1188.0, 4.0,
                        sign * 30.0, 25.0, -0.04, floor, c_env)
    kit.road_markings(c_env, 1120.0, 1199.0)
    for i, st in enumerate((1132.0, 1158.0, 1185.0)):
        for sign, side in ((-1.0, "L"), (1.0, "R")):
            kit.reflector_post("ENV_PROP_Reflector_%s_%d" % (side, i), st,
                               sign * (ROAD_HALF_WIDTH + 0.42), c_env)
    # The kit conifers read as stacked cones at 50 mm, so this look-dev pass has
    # no forest: the Poly Haven fir meshes are the next step (see LOOKDEV_S12.md).

    # ---- concrete portal ----
    mat_concrete = pbr_material("MAT_Concrete_S12", TEX_CONCRETE, "concrete_wall_004",
                                repeat_m=3.2, tint=(0.64, 0.67, 0.72), darken=0.72,
                                normal_strength=2.0, coat=0.40, coat_rough=0.22, grime=0.5,
                                grime_streaks=False)
    mat_tunnel = _new_mat("MAT_Tunnel_Dark_S12")
    bs = mat_tunnel.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (0.004, 0.004, 0.005, 1.0)
    bs.inputs["Roughness"].default_value = 0.9
    bs.inputs["Specular IOR Level"].default_value = 0.15

    heading = corridor.frame(PORTAL_STATION)["heading_rad"]
    for side, nm in ((-1.0, "L"), (1.0, "R")):
        jamb = make_box("ENV_PORTAL_JAMB_%s_S12" % nm, (1.05, 2.6, 6.5),
                        corridor.point(PORTAL_STATION, side * 6.05, 3.25), c_portal, mat_concrete,
                        (0.0, 0.0, heading))
        add_bevel(jamb)
    lintel = make_box("ENV_PORTAL_LINTEL_S12", (13.2, 2.6, 1.2),
                      corridor.point(PORTAL_STATION, 0.0, 7.1), c_portal, mat_concrete,
                      (0.0, 0.0, heading))
    add_bevel(lintel)
    # dark tunnel mouth: a deep, almost black box behind the frame
    make_box("ENV_PORTAL_MOUTH_S12", (10.6, 6.0, 6.6),
             corridor.point(PORTAL_STATION + 3.6, 0.0, 3.28), c_portal, mat_tunnel,
             (0.0, 0.0, heading))

    # ---- rock hillside ----
    mat_rock = pbr_material("MAT_RockFace_S12", TEX_ROCK, "rock_face_03",
                            repeat_m=6.0, tint=(0.64, 0.69, 0.78), darken=0.66,
                            normal_strength=2.2, coat=0.30, coat_rough=0.28, grime=0.5)
    hill = build_hillside(c_env, mat_rock, c_env)

    # ---- rockfall ----
    rubble = build_rockfall(c_rubble, c_rubble, rng)

    # ---- red seep + eye glint ----
    mat_seep = emission_material("MAT_TailSeep_S12", (1.0, 0.05, 0.02), 5.0)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=0.055,
                                        location=Vector(corridor.point(1199.05, 2.35, 0.62)))
    seep = bpy.context.active_object
    seep.name = "FX_TAILSEEP_S12"
    seep.data.materials.append(mat_seep)
    for c in list(seep.users_collection):
        c.objects.unlink(seep)
    c_fx.objects.link(seep)
    kit.add_point(scene, "LGT_TAILSEEP_S12", Vector(corridor.point(1198.75, 2.35, 0.66)), energy=6.0,
                  color=(1.0, 0.06, 0.02), radius=0.05, collection=c_lgt)

    mat_eye = emission_material("MAT_EyeGlint_S12", (1.0, 0.42, 0.07), 14.0)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=0.026,
                                        location=Vector(corridor.point(1200.4, -2.55, 4.72)))
    eye = bpy.context.active_object
    eye.name = "FX_EYEGLINT_S12"
    eye.data.materials.append(mat_eye)
    for c in list(eye.users_collection):
        c.objects.unlink(eye)
    c_fx.objects.link(eye)

    # ---- atmosphere ----
    build_dawn_world(scene, fog_density=args.fog, sky_strength=2.1)
    add_lighting(scene, c_lgt, args)

    # low ground mist over the road in front of the portal
    mist_mat = cloud_mist_material("MAT_GroundMist_S12", density=0.007)
    mist_c = Vector(corridor.point(PORTAL_STATION - 16.0, 0.0, 0.9))
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=mist_c)
    mist = bpy.context.active_object
    mist.name = "FX_GROUNDMIST_S12"
    mist.scale = (34.0, 40.0, 1.8)
    mist.rotation_euler = (0.0, 0.0, heading)
    mist.data.materials.append(mist_mat)
    for c in list(mist.users_collection):
        c.objects.unlink(mist)
    c_fx.objects.link(mist)

    # faint rain: own material so the streaks do not glow white against the sky
    rain_mat = _new_mat("MAT_Rain_Dim_S12")
    rnt = rain_mat.node_tree
    for n in list(rnt.nodes):
        rnt.nodes.remove(n)
    r_out = rnt.nodes.new("ShaderNodeOutputMaterial")
    r_mix = rnt.nodes.new("ShaderNodeMixShader")
    r_tr = rnt.nodes.new("ShaderNodeBsdfTransparent")
    r_gl = rnt.nodes.new("ShaderNodeBsdfPrincipled")
    r_gl.inputs["Base Color"].default_value = (0.55, 0.60, 0.68, 1.0)
    r_gl.inputs["Roughness"].default_value = 0.15
    r_gl.inputs["IOR"].default_value = 1.33
    r_mix.inputs[0].default_value = 0.18
    rnt.links.new(r_tr.outputs[0], r_mix.inputs[1])
    rnt.links.new(r_gl.outputs[0], r_mix.inputs[2])
    rnt.links.new(r_mix.outputs[0], r_out.inputs["Surface"])
    rain_origin = Vector(corridor.point(PORTAL_STATION - 18.0, 0.0, 0.0))
    kit.rain_streaks(c_fx, rain_origin, extent=(9.0, 16.0, 5.0), count=args.rain,
                     seed=5, length=0.22, width=0.0030, slant=(0.035, 0.012), material=rain_mat)

    # ---- camera ----
    cam_loc = Vector(corridor.point(CAM_STATION, CAM_LATERAL, CAM_HEIGHT))
    cam_aim = Vector(corridor.point(AIM_STATION, 0.0, AIM_HEIGHT))
    cam_focus = Vector(corridor.point(PORTAL_STATION - 1.5, 0.0, 2.2))
    cam = kit.make_camera(scene, "CAM_S12_A", cam_loc, cam_aim, lens=LENS_MM, fstop=4.0,
                          focus_point=cam_focus, collection=c_cam)

    kit.configure_render(scene, res=args.res, samples=args.samples, exposure=args.exposure)
    scene.cycles.seed = SEED
    if not args.no_bloom:
        kit.add_bloom(scene, threshold=1.0, size=6, mix=-0.75)
    scene.render.filepath = "//frames/S12_TITLE_CARD_"

    # markers from shot.json
    shot = {}
    if os.path.isfile(args.shot_json):
        with open(args.shot_json, encoding="utf-8") as fh:
            shot = json.load(fh)
    for name, frame in sorted(shot.get("markers", {}).items(), key=lambda kv: kv[1]):
        scene.timeline_markers.new(name, frame=int(frame))

    scene["tlm_shot_id"] = SHOT_ID
    scene["tlm_build_status"] = "lookdev"
    return scene, cam, road, hill, rubble


def main():
    args = parse_args()
    args.res = tuple(int(v) for v in args.res.lower().split("x"))
    t0 = time.time()
    scene, cam, road, hill, rubble = build_scene(args)
    build_s = round(time.time() - t0, 2)
    print("S12_LOOKDEV_OK", json.dumps({"build_seconds": build_s,
                                        "objects": len(scene.objects),
                                        "rubble": len(rubble)}))

    result = {"shot": SHOT_ID, "status": "lookdev", "frame": args.frame,
              "resolution": list(args.res), "samples": args.samples,
              "exposure": args.exposure, "fog": args.fog, "sun": args.sun,
              "sky": args.sky, "camera": cam.name, "build_seconds": build_s,
              "object_count": len(scene.objects)}

    if args.render:
        png = os.path.abspath(args.render)
        os.makedirs(os.path.dirname(png), exist_ok=True)
        scene.render.filepath = png
        t = time.time()
        bpy.ops.render.render(write_still=True)
        secs = round(time.time() - t, 2)
        result["render_seconds"] = secs
        result["render_file"] = png
        result["render_bytes"] = os.path.getsize(png) if os.path.exists(png) else 0
        print("S12_LOOKDEV_RENDER_OK", json.dumps({"seconds": secs,
                                                   "bytes": result["render_bytes"]}))

    if args.no_save:
        return 0

    out = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=out, check_existing=False)
    result["blend"] = out
    result["blend_bytes"] = os.path.getsize(out)
    with open(os.path.splitext(out)[0] + ".json", "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=2)
    print("S12_LOOKDEV_SAVED", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
