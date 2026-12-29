"""THE LAST MILE — BLACKPINE CORRIDOR look-dev kit (Agent 1).

Reusable Blender building blocks for night-road look development and shot
blocking. Every on-road object is placed through Agent 2's official world helper
(`scripts/scene_generation/world_helper.py`), never with hard-coded world
coordinates (docs/architecture/WORLD_LAYOUT.md 5).

Contents:
  * wet asphalt from CC0 PBR maps (TEX_ASPHALT_02, Poly Haven) + puddle mask
  * road ribbon, lane markings, gravel verges, forest floor
  * procedural conifers (tiered) and a scattered forest strip
  * reflector posts
  * rain streaks (one mesh object)
  * world fog volume + night/pre-dawn sky presets
  * camera and headlight helpers, car rig placement

Not a shot builder on its own: shot scripts (blender/shots/<SHOT>/) call it.
All materials are procedural or use files under assets/textures/ (never in git).
"""
from __future__ import annotations

import math
import os
import random
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

# --------------------------------------------------------------------------
# Repo paths and Agent 2's world helper
# --------------------------------------------------------------------------
KIT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(KIT_DIR, "..", "..", ".."))
if os.path.join(REPO_ROOT, "scripts", "scene_generation") not in sys.path:
    sys.path.insert(0, os.path.join(REPO_ROOT, "scripts", "scene_generation"))
import world_helper  # noqa: E402  (Agent 2 module, read-only use)

TEX_ASPHALT = os.path.join(REPO_ROOT, "assets", "textures", "TEX_ASPHALT_02")

# World conventions (D-011): 1 BU = 1 m, Z up, +Y forward at heading 0.


def world_pos(station, lateral=0.0, height=0.0):
    return Vector(world_helper.CORRIDOR.point(station, lateral, height))


def heading_z(station):
    """Z rotation that turns a +Y-forward asset to the road heading at station."""
    return -world_helper.CORRIDOR.world(station)["heading_rad"]


def local_to_world(station, lateral, height, fx, fy, fz):
    """Car/local offset (fx right, fy forward, fz up) -> world Vector."""
    h = world_helper.CORRIDOR.world(station)["heading_rad"]
    base = world_pos(station, lateral, height)
    # forward = (sin h, cos h, 0); right = (cos h, -sin h, 0)
    return base + Vector((math.sin(h) * fy + math.cos(h) * fx,
                          math.cos(h) * fy - math.sin(h) * fx,
                          fz))


# --------------------------------------------------------------------------
# Materials
# --------------------------------------------------------------------------
def _mat(name):
    mat = bpy.data.materials.get(name)
    if mat is None:
        mat = bpy.data.materials.new(name)
        mat.use_nodes = True
    return mat


def _bsdf(mat):
    return mat.node_tree.nodes["Principled BSDF"]


def _set(bsdf, **kw):
    names = {"base": "Base Color", "metallic": "Metallic", "rough": "Roughness",
             "ior": "IOR", "coat": "Coat Weight", "coat_rough": "Coat Roughness",
             "transmission": "Transmission Weight", "alpha": "Alpha"}
    for k, v in kw.items():
        key = names[k]
        if key in bsdf.inputs:
            bsdf.inputs[key].default_value = (*v, 1.0) if isinstance(v, tuple) else v


def wet_asphalt_material(name="MAT_ENV_Asphalt_Wet", tex_dir=TEX_ASPHALT, tile=4.0,
                         wetness=1.0, puddle_bias=0.0):
    """Wet asphalt: CC0 PBR maps + large puddle mask + water film coat.

    UV map: u = lateral metres / tile, v = station metres / tile (set by
    road_ribbon). Base albedo darkens when wet (QUALITY_STANDARDS M-01).
    """
    mat = _mat(name)
    nt = mat.node_tree
    nodes, links = nt.nodes, nt.links
    bsdf = _bsdf(mat)
    _set(bsdf, metallic=0.0, ior=1.5, coat=0.55 * wetness, coat_rough=0.035)
    if "Coat Tint" in bsdf.inputs:
        bsdf.inputs["Coat Tint"].default_value = (0.85, 0.90, 1.0, 1.0)

    def img(fname, non_color=False, loc=(-900, 0)):
        node = nodes.new("ShaderNodeTexImage")
        path = os.path.join(tex_dir, fname)
        if os.path.exists(path):
            node.image = bpy.data.images.load(path, check_existing=True)
            if non_color:
                node.image.colorspace_settings.name = "Non-Color"
        else:
            print("KIT WARN: texture missing, procedural fallback:", path)
        node.location = loc
        return node

    tc = nodes.new("ShaderNodeTexCoord")
    diff = img("asphalt_02_diff_2k.jpg", loc=(-900, 300))
    rough = img("asphalt_02_rough_2k.jpg", non_color=True, loc=(-900, 0))
    nor = img("asphalt_02_nor_gl_2k.jpg", non_color=True, loc=(-900, -300))
    links.new(tc.outputs["UV"], diff.inputs["Vector"])
    links.new(tc.outputs["UV"], rough.inputs["Vector"])
    links.new(tc.outputs["UV"], nor.inputs["Vector"])
    # puddle mask: stretched noise in road (UV) space
    uv_map = nodes.new("ShaderNodeMapping")
    uv_map.name = "Mapping_Puddles"
    uv_map.inputs["Scale"].default_value = (0.30, 0.075, 0.0)
    links.new(tc.outputs["UV"], uv_map.inputs["Vector"])
    pnoise = nodes.new("ShaderNodeTexNoise")
    pnoise.name = "Noise_Puddles"
    pnoise.inputs["Scale"].default_value = 1.0
    pnoise.inputs["Detail"].default_value = 5.0
    pnoise.inputs["Roughness"].default_value = 0.58
    links.new(uv_map.outputs["Vector"], pnoise.inputs["Vector"])
    pramp = nodes.new("ShaderNodeValToRGB")
    pramp.name = "ColorRamp_PuddleMask"
    pramp.color_ramp.elements[0].position = max(0.0, 0.40 - puddle_bias)
    pramp.color_ramp.elements[1].position = min(1.0, 0.58 - puddle_bias)
    pramp.color_ramp.elements[0].color = (1, 1, 1, 1)   # puddle
    pramp.color_ramp.elements[1].color = (0, 0, 0, 1)   # damp asphalt
    links.new(pnoise.outputs["Fac"], pramp.inputs["Fac"])
    puddle = pramp.outputs["Color"]

    # albedo: darken the texture; puddles are darker and less textured
    hsv = nodes.new("ShaderNodeHueSaturation")
    hsv.inputs["Saturation"].default_value = 0.82
    hsv.inputs["Value"].default_value = 0.68
    links.new(diff.outputs["Color"], hsv.inputs["Color"])
    mix_col = nodes.new("ShaderNodeMix")
    mix_col.data_type = "RGBA"
    mix_col.inputs["A"].default_value = (0.012, 0.014, 0.016, 1.0)   # water depth
    links.new(puddle, mix_col.inputs["Factor"])
    links.new(hsv.outputs["Color"], mix_col.inputs["B"])
    links.new(mix_col.outputs["Result"], bsdf.inputs["Base Color"])

    # roughness: damp asphalt ~ 0.18-0.55 * wetness, puddle ~ 0.015
    rmap = nodes.new("ShaderNodeMath")
    rmap.operation = "MULTIPLY_ADD"
    rmap.inputs[1].default_value = 0.55 * wetness
    rmap.inputs[2].default_value = 0.10
    links.new(rough.outputs["Color"], rmap.inputs[0])
    rmix = nodes.new("ShaderNodeMix")
    rmix.data_type = "FLOAT"
    rmix.inputs["A"].default_value = 0.015
    links.new(puddle, rmix.inputs["Factor"])
    links.new(rmap.outputs["Value"], rmix.inputs["B"])
    links.new(rmix.outputs["Result"], bsdf.inputs["Roughness"])

    # bump: normal map, flattened inside puddles (still water)
    bstr = nodes.new("ShaderNodeMath")
    bstr.operation = "MULTIPLY"
    bstr.inputs[1].default_value = 0.55
    inv = nodes.new("ShaderNodeMath")
    inv.operation = "SUBTRACT"
    inv.inputs[0].default_value = 1.0
    links.new(puddle, inv.inputs[1])
    links.new(inv.outputs["Value"], bstr.inputs[0])
    nmap2 = nodes.new("ShaderNodeNormalMap")
    nmap2.inputs["Strength"].default_value = 0.55
    links.new(nor.outputs["Color"], nmap2.inputs["Color"])
    links.new(bstr.outputs["Value"], nmap2.inputs["Strength"])
    links.new(nmap2.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def road_paint_material(name="MAT_ENV_RoadPaint_Wet", worn=0.80):
    mat = _mat(name)
    nt = mat.node_tree
    bsdf = _bsdf(mat)
    _set(bsdf, metallic=0.0, rough=0.46, coat=0.45, coat_rough=0.08)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 2.2
    noise.inputs["Detail"].default_value = 8.0
    noise.inputs["Roughness"].default_value = 0.7
    nt.links.new(tc.outputs["UV"], noise.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.name = "ColorRamp_PaintWear"
    ramp.color_ramp.elements[0].position = 0.36 + worn * 0.25
    ramp.color_ramp.elements[0].color = (0.30, 0.31, 0.29, 1.0)
    ramp.color_ramp.elements[1].position = 0.62 + worn * 0.25
    ramp.color_ramp.elements[1].color = (0.065, 0.070, 0.070, 1.0)
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    return mat


def gravel_material(name="MAT_ENV_Gravel_Wet"):
    mat = _mat(name)
    nt = mat.node_tree
    bsdf = _bsdf(mat)
    _set(bsdf, metallic=0.0, rough=0.55, coat=0.35, coat_rough=0.12)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 22.0
    noise.inputs["Detail"].default_value = 10.0
    noise.inputs["Roughness"].default_value = 0.7
    nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.name = "ColorRamp_Gravel"
    ramp.color_ramp.elements[0].position = 0.35
    ramp.color_ramp.elements[0].color = (0.020, 0.021, 0.023, 1.0)
    ramp.color_ramp.elements[1].position = 0.68
    ramp.color_ramp.elements[1].color = (0.085, 0.085, 0.080, 1.0)
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.6
    bump.inputs["Distance"].default_value = 0.03
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def forest_floor_material(name="MAT_ENV_ForestFloor_Wet"):
    mat = _mat(name)
    nt = mat.node_tree
    bsdf = _bsdf(mat)
    _set(bsdf, metallic=0.0, rough=0.72, coat=0.2, coat_rough=0.2)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 0.9
    noise.inputs["Detail"].default_value = 8.0
    noise.inputs["Roughness"].default_value = 0.65
    nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.name = "ColorRamp_Floor"
    ramp.color_ramp.elements[0].position = 0.35
    ramp.color_ramp.elements[0].color = (0.012, 0.011, 0.008, 1.0)
    ramp.color_ramp.elements[1].position = 0.7
    ramp.color_ramp.elements[1].color = (0.040, 0.038, 0.022, 1.0)
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.8
    bump.inputs["Distance"].default_value = 0.12
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def conifer_materials():
    bark = _mat("MAT_ENV_Conifer_Bark_Wet")
    _set(_bsdf(bark), base=(0.022, 0.018, 0.014), metallic=0.0, rough=0.72,
         coat=0.35, coat_rough=0.15)
    nt = bark.node_tree
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (8.0, 8.0, 1.2)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 3.0
    noise.inputs["Detail"].default_value = 8.0
    nt.links.new(mp.outputs["Vector"], noise.inputs["Vector"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.7
    bump.inputs["Distance"].default_value = 0.06
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], _bsdf(bark).inputs["Normal"])

    needles = _mat("MAT_ENV_Conifer_Needles_Wet")
    nnt = needles.node_tree
    nbs = _bsdf(needles)
    _set(nbs, base=(0.008, 0.016, 0.009), metallic=0.0, rough=0.58, coat=0.3,
         coat_rough=0.2)
    tc2 = nnt.nodes.new("ShaderNodeTexCoord")
    n2 = nnt.nodes.new("ShaderNodeTexNoise")
    n2.inputs["Scale"].default_value = 3.5
    n2.inputs["Detail"].default_value = 6.0
    nnt.links.new(tc2.outputs["Object"], n2.inputs["Vector"])
    c2 = nnt.nodes.new("ShaderNodeValToRGB")
    c2.color_ramp.elements[0].position = 0.35
    c2.color_ramp.elements[0].color = (0.004, 0.009, 0.005, 1.0)
    c2.color_ramp.elements[1].position = 0.7
    c2.color_ramp.elements[1].color = (0.016, 0.030, 0.012, 1.0)
    nnt.links.new(n2.outputs["Fac"], c2.inputs["Fac"])
    nnt.links.new(c2.outputs["Color"], nbs.inputs["Base Color"])
    bump2 = nnt.nodes.new("ShaderNodeBump")
    bump2.inputs["Strength"].default_value = 0.9
    bump2.inputs["Distance"].default_value = 0.12
    nnt.links.new(n2.outputs["Fac"], bump2.inputs["Height"])
    nnt.links.new(bump2.outputs["Normal"], nbs.inputs["Normal"])
    return bark, needles


def rain_material(name="MAT_FX_RainStreaks", alpha=0.55):
    mat = _mat(name)
    nt = mat.node_tree
    nodes, links = nt.nodes, nt.links
    for n in list(nodes):
        nodes.remove(n)
    out = nodes.new("ShaderNodeOutputMaterial")
    mix = nodes.new("ShaderNodeMixShader")
    transp = nodes.new("ShaderNodeBsdfTransparent")
    gloss = nodes.new("ShaderNodeBsdfPrincipled")
    _set(gloss, base=(0.82, 0.88, 0.95), rough=0.06, metallic=0.0, ior=1.33,
         transmission=0.85)
    mix.inputs[0].default_value = float(alpha)
    links.new(transp.outputs[0], mix.inputs[1])
    links.new(gloss.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], out.inputs["Surface"])
    return mat
