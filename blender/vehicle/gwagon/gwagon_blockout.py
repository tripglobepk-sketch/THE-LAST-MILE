"""THE LAST MILE — VEH_GWAGON_01 in-house blockout builder (Agent 1, T-014).

Scripted G-Class-style hero vehicle for the animatic and fast proxy renders.
The production car is the REAL model in gwagon_real.py (D-028); this blockout
is the fallback when the STL is missing and the light proxy for animatic
frames. It keeps the original blockout contract dimensions (old estimate):
length 4.87 m, width 1.98 m (with mirrors), height 1.97 m (with roof rails),
wheelbase 2.89 m, track 1.64 m, tire diameter 0.80 m.
The real model measures 4.87 x 1.97 body (2.29 over mirrors) x 2.01 m,
wheelbase 2.91 m (see docs/asset_research/GWAGON_REAL_MODEL.md).

Local frame: origin on the ground at the centre of the wheelbase, +Y forward,
+Z up, +X to the vehicle's right. 1 BU = 1 m.

The build is deterministic (no random numbers) and runs headless:

    blender -b --factory-startup --python blender/vehicle/gwagon/gwagon_blockout.py -- \
        --out build/vehicle/VEH_GWAGON_01_blockout.blend \
        --render build/vehicle/previews/ --samples 32 --res 1280x720

Outputs (never committed, see .gitignore): a .blend with the asset, studio
preview PNGs, and a JSON summary next to the .blend.

This is a BLOCKOUT: correct proportions, silhouette, paint/glass/light
materials and separate wheels. It has no sculpted surface detail. The node
names, wheel origins, dimensions and light positions are the contract that
shot builds use. The studio preview and CLI code live in
gwagon_blockout_studio.py and are re-exported at the end of this file.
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

# --------------------------------------------------------------------------
# Contract constants (metres)
# --------------------------------------------------------------------------
LENGTH = 4.87
WIDTH = 1.98          # with mirrors
HEIGHT = 1.97         # with roof rails
WHEELBASE = 2.89
TRACK = 1.64
TIRE_RADIUS = 0.40
TIRE_WIDTH = 0.28
BODY_HALF_W = 0.93    # painted body half width (flares sit just outside)
AXLE_F = WHEELBASE / 2.0
AXLE_R = -WHEELBASE / 2.0
Y_FRONT = 2.44
Y_REAR = -2.25        # body rear; spare wheel cover reaches -2.43
HEADLIGHT_Z = 1.13
HEADLIGHT_X = 0.62

ROOT_NAME = "VEH_GWAGON_01"


# --------------------------------------------------------------------------
# Materials
# --------------------------------------------------------------------------
def _principled(name, base=(0.5, 0.5, 0.5), metallic=0.0, roughness=0.5,
                coat=0.0, coat_rough=0.03, transmission=0.0, ior=1.45,
                emission=None, emission_strength=0.0, coat_tint=None):
    mat = bpy.data.materials.get(name)
    if mat is not None:
        return mat
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*base, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["IOR"].default_value = ior
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = coat
        bsdf.inputs["Coat Roughness"].default_value = coat_rough
        if coat_tint is not None and "Coat Tint" in bsdf.inputs:
            bsdf.inputs["Coat Tint"].default_value = (*coat_tint, 1.0)
    if "Transmission Weight" in bsdf.inputs:
        bsdf.inputs["Transmission Weight"].default_value = transmission
    if emission is not None:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


def make_materials():
    """Shared material set. Names are the contract for shot restyle."""
    return {
        # Deep gloss black metallic paint with clear coat (QUALITY_STANDARDS M-07)
        "paint": _principled("MAT_GWAGON_Paint_Black", base=(0.010, 0.011, 0.013),
                             metallic=0.85, roughness=0.22, coat=1.0, coat_rough=0.025),
        "glass": _principled("MAT_GWAGON_Glass_Dark", base=(0.020, 0.026, 0.032),
                             metallic=0.0, roughness=0.02, transmission=0.82, ior=1.52),
        "interior": _principled("MAT_GWAGON_Interior_Dark", base=(0.012, 0.012, 0.014),
                                roughness=0.85),
        "trim": _principled("MAT_GWAGON_Trim_Black", base=(0.018, 0.018, 0.020),
                            roughness=0.45),
        "chrome": _principled("MAT_GWAGON_Chrome", base=(0.82, 0.84, 0.86),
                              metallic=1.0, roughness=0.08),
        "rubber": _principled("MAT_GWAGON_Rubber", base=(0.014, 0.014, 0.015),
                              roughness=0.82),
        "rim": _principled("MAT_GWAGON_Rim", base=(0.48, 0.50, 0.52),
                           metallic=1.0, roughness=0.28),
        "headlight": _principled("MAT_GWAGON_Headlight_LED", base=(0.95, 0.97, 1.0),
                                 roughness=0.1, emission=(0.90, 0.95, 1.0),
                                 emission_strength=60.0),
        "tail": _principled("MAT_GWAGON_Taillight", base=(0.5, 0.02, 0.015),
                            roughness=0.15, emission=(1.0, 0.035, 0.02),
                            emission_strength=22.0),
        "amber": _principled("MAT_GWAGON_Indicator_Amber", base=(0.6, 0.25, 0.02),
                             roughness=0.15, emission=(1.0, 0.42, 0.04),
                             emission_strength=7.0),
        "plate": _principled("MAT_GWAGON_Plate", base=(0.72, 0.72, 0.70), roughness=0.35),
    }


# --------------------------------------------------------------------------
# Geometry helpers
# --------------------------------------------------------------------------
def _link(obj, coll):
    coll.objects.link(obj)
    return obj


def _set_material(obj, mat):
    obj.data.materials.clear()
    obj.data.materials.append(mat)


def _bevel(obj, width=0.015, segments=2, angle_deg=35.0):
    if width <= 0.0:
        return
    mod = obj.modifiers.new("Bevel", "BEVEL")
    mod.width = width
    mod.segments = segments
    mod.limit_method = "ANGLE"
    mod.angle_limit = math.radians(angle_deg)
    mod.harden_normals = False
    mod.miter_outer = "MITER_ARC"
    for poly in obj.data.polygons:
        poly.use_smooth = True
    if hasattr(obj.data, "use_auto_smooth"):
        obj.data.use_auto_smooth = True
        obj.data.auto_smooth_angle = math.radians(50.0)


def add_box(name, size, loc, mat, coll, parent=None, bevel=0.015, rot=(0.0, 0.0, 0.0)):
    """Axis-aligned box. size = (x, y, z) full extents. loc = centre."""
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.location = Vector(loc)
    obj.rotation_euler = rot
    _link(obj, coll)
    _set_material(obj, mat)
    if parent is not None:
        obj.parent = parent
    _bevel(obj, bevel)
    return obj


def add_cyl(name, radius, depth, loc, mat, coll, axis="X", parent=None,
            segments=32, bevel=0.008, radius2=None):
    """Cylinder centred on loc; axis is the cylinder axis."""
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    r2 = radius if radius2 is None else radius2
    rot = {
        "Z": Matrix.Identity(4),
        "X": Matrix.Rotation(math.radians(90.0), 4, "Y"),
        "Y": Matrix.Rotation(math.radians(-90.0), 4, "X"),
    }[axis]
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segments,
                          radius1=radius, radius2=r2, depth=depth, matrix=rot)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.location = Vector(loc)
    _link(obj, coll)
    _set_material(obj, mat)
    if parent is not None:
        obj.parent = parent
    _bevel(obj, bevel, segments=2, angle_deg=40.0)
    return obj


def add_uv_sphere(name, radius, loc, mat, coll, parent=None, scale=(1, 1, 1),
                  segments=20, rings=12):
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segments, v_segments=rings, radius=radius)
    bmesh.ops.scale(bm, vec=Vector(scale), verts=bm.verts)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.location = Vector(loc)
    _link(obj, coll)
    _set_material(obj, mat)
    if parent is not None:
        obj.parent = parent
    for poly in obj.data.polygons:
        poly.use_smooth = True
    return obj


def _apply_booleans(obj, cutters):
    """Boolean-difference the cutters into obj, then delete the cutters."""
    for cutter in cutters:
        mod = obj.modifiers.new("Cut_" + cutter.name, "BOOLEAN")
        mod.operation = "DIFFERENCE"
        mod.solver = "EXACT"
        mod.object = cutter
    # move booleans first so they evaluate before the bevel
    with bpy.context.temp_override(object=obj, active_object=obj, selected_objects=[obj]):
        for _ in range(len(cutters)):
            bpy.ops.object.modifier_move_to_index(modifier=obj.modifiers[-1].name, index=0)
        for mod in list(obj.modifiers):
            if mod.type == "BOOLEAN":
                bpy.ops.object.modifier_apply(modifier=mod.name)
    for cutter in cutters:
        mesh = cutter.data
        bpy.data.objects.remove(cutter, do_unlink=True)
        if mesh.users == 0:
            bpy.data.meshes.remove(mesh)


# --------------------------------------------------------------------------
# Vehicle parts
# --------------------------------------------------------------------------
def build_wheel(name, loc, mats, coll, parent, side):
    """Wheel empty at the wheel centre (spin it around local X).

    All parts are built in wheel-local coordinates and parented to the empty.
    The empty is the single object an animation rig needs to rotate.
    """
    x, y, z = loc
    empty = bpy.data.objects.new(name, None)
    empty.empty_display_type = "CIRCLE"
    empty.empty_display_size = 0.45
    empty.location = Vector((x, y, z))
    empty.parent = parent
    empty["wheel_radius_m"] = TIRE_RADIUS
    coll.objects.link(empty)

    add_cyl(name + "_Tire", TIRE_RADIUS, TIRE_WIDTH, (0, 0, 0), mats["rubber"], coll,
            axis="X", parent=empty, segments=48, bevel=0.035)
    # sidewall shoulders round the blockout tire profile
    for dx in (-TIRE_WIDTH * 0.36, TIRE_WIDTH * 0.36):
        add_uv_sphere(name + "_Shoulder", 1.0, (dx, 0, 0), mats["rubber"], coll,
                      parent=empty, scale=(0.035, 0.355, 0.355))
    add_cyl(name + "_Rim", 0.255, TIRE_WIDTH + 0.012, (0, 0, 0), mats["rim"], coll,
            axis="X", parent=empty, segments=32, bevel=0.012)
    add_cyl(name + "_Hub", 0.075, TIRE_WIDTH + 0.04, (0, 0, 0), mats["chrome"], coll,
            axis="X", parent=empty, segments=20, bevel=0.006)
    # 5 spokes on the outer face, radial in the wheel (Y-Z) plane
    face_x = side * (TIRE_WIDTH * 0.5 + 0.010)
    for k in range(5):
        ang = 2.0 * math.pi * k / 5.0
        sp = add_box(name + "_Spoke%d" % k, (0.028, 0.055, 0.245),
                     (0.0, 0.0, 0.0), mats["rim"], coll, parent=empty, bevel=0.008)
        sp.data.transform(Matrix.Rotation(ang, 4, "X"))
        sp.data.transform(Matrix.Translation(Vector((face_x, 0.0, 0.0))))
    return empty


def _reorigin(obj, loc, parent):
    """Move an object to loc and set its parent (kept for shot-build helpers)."""
    obj.location = Vector(loc)
    if parent is not None:
        obj.parent = parent


def build_gwagon(collection=None, root_name=ROOT_NAME):
    """Build VEH_GWAGON_01 and return its root empty.

    The root empty sits at the ground point under the wheelbase centre.
    Every part is a child of the root and uses a fixed name.
    """
    scene = bpy.context.scene
    coll = collection or bpy.data.collections.get("VEH_GWAGON_01")
    if coll is None:
        coll = bpy.data.collections.new("VEH_GWAGON_01")
        scene.collection.children.link(coll)
    mats = make_materials()

    root = bpy.data.objects.new(root_name, None)
    root.empty_display_type = "ARROWS"
    root.empty_display_size = 0.5
    root["asset_id"] = "VEH_GWAGON_01"
    root["dimensions_m"] = [LENGTH, WIDTH, HEIGHT]
    root["wheelbase_m"] = WHEELBASE
    root["tire_radius_m"] = TIRE_RADIUS
    root["model_state"] = "BLOCKOUT (Agent 1, in-house; fallback/proxy for the real model D-028)"
    coll.objects.link(root)

    # ---------------- painted body shell with wheel arches ----------------
    body = add_box("VEH_GWAGON_01_Body", (2 * BODY_HALF_W, Y_FRONT - Y_REAR, 0.80),
                   (0.0, (Y_FRONT + Y_REAR) / 2.0, 0.82), mats["paint"], coll,
                   parent=root, bevel=0.03)
    cutters = []
    for y in (AXLE_F, AXLE_R):
        cutters.append(add_cyl("cut_arch_f", 0.53, 2.2, (0.0, y, TIRE_RADIUS),
                               mats["trim"], coll, axis="X", segments=40, bevel=0.0))
    _apply_booleans(body, cutters)

    # wheel-arch flares: squared G-Class style lips around each arch
    for y in (AXLE_F, AXLE_R):
        for sx in (-1.0, 1.0):
            add_box("VEH_GWAGON_01_Flare_%s%s" % ("F" if y > 0 else "R", "R" if sx > 0 else "L"),
                    (0.07, 1.06, 0.10), (sx * (BODY_HALF_W + 0.015), y, TIRE_RADIUS + 0.44),
                    mats["trim"], coll, parent=root, bevel=0.02)
            add_box("VEH_GWAGON_01_FlarePost_%s%s" % ("F" if y > 0 else "R", "R" if sx > 0 else "L"),
                    (0.07, 0.10, 0.30), (sx * (BODY_HALF_W + 0.015), y + 0.50 * (1 if y > 0 else -1), TIRE_RADIUS + 0.30),
                    mats["trim"], coll, parent=root, bevel=0.02)
            add_box("VEH_GWAGON_01_FlarePost2_%s%s" % ("F" if y > 0 else "R", "R" if sx > 0 else "L"),
                    (0.07, 0.10, 0.30), (sx * (BODY_HALF_W + 0.015), y - 0.50 * (1 if y > 0 else -1), TIRE_RADIUS + 0.30),
                    mats["trim"], coll, parent=root, bevel=0.02)

    # side sill / rocker panel (dark)
    for sx in (-1.0, 1.0):
        add_box("VEH_GWAGON_01_Sill_%s" % ("R" if sx > 0 else "L"), (0.05, 1.95, 0.12),
                (sx * (BODY_HALF_W + 0.01), 0.0, 0.50), mats["trim"], coll, parent=root,
                bevel=0.015)

    # ---------------- hood, front fascia, grille ----------------
    add_box("VEH_GWAGON_01_Hood", (1.74, 1.42, 0.085), (0.0, 1.70, 1.245),
            mats["paint"], coll, parent=root, bevel=0.025)
    # raised hood centre
    add_box("VEH_GWAGON_01_HoodCentre", (0.96, 1.30, 0.035), (0.0, 1.70, 1.295),
            mats["paint"], coll, parent=root, bevel=0.02)
    # front face below the hood
    add_box("VEH_GWAGON_01_FrontFascia", (1.84, 0.08, 0.66), (0.0, Y_FRONT - 0.055, 0.86),
            mats["paint"], coll, parent=root, bevel=0.025)
    # grille recess + vertical slats
    add_box("VEH_GWAGON_01_Grille", (1.02, 0.05, 0.42), (0.0, Y_FRONT - 0.035, 1.06),
            mats["trim"], coll, parent=root, bevel=0.02)
    for i in range(-3, 4):
        add_box("VEH_GWAGON_01_GrilleSlat_%d" % (i + 3), (0.035, 0.035, 0.38),
                (i * 0.14, Y_FRONT - 0.020, 1.06), mats["chrome"], coll, parent=root,
                bevel=0.008)
    # plain centre boss (no brand logo, D-013)
    add_cyl("VEH_GWAGON_01_GrilleBoss", 0.10, 0.03, (0.0, Y_FRONT - 0.025, 1.13),
            mats["chrome"], coll, axis="Y", parent=root, bevel=0.006)
    # indicators on the front fender tops
    for sx in (-1.0, 1.0):
        add_box("VEH_GWAGON_01_Indicator_%s" % ("R" if sx > 0 else "L"),
                (0.16, 0.10, 0.07), (sx * 0.72, Y_FRONT - 0.30, 1.30),
                mats["amber"], coll, parent=root, bevel=0.02)

    # round LED headlights (emissive lens; real lights are added per shot)
    for sx in (-1.0, 1.0):
        side = "R" if sx > 0 else "L"
        add_cyl("VEH_GWAGON_01_HeadlightHousing_" + side, 0.135, 0.06,
                (sx * HEADLIGHT_X, Y_FRONT - 0.045, HEADLIGHT_Z), mats["trim"], coll,
                axis="Y", parent=root, bevel=0.01)
        add_uv_sphere("VEH_GWAGON_01_HeadlightLens_" + side, 0.112,
                      (sx * HEADLIGHT_X, Y_FRONT - 0.035, HEADLIGHT_Z), mats["headlight"],
                      coll, parent=root, scale=(1.0, 0.28, 1.0))
        add_cyl("VEH_GWAGON_01_HeadlightRing_" + side, 0.122, 0.025,
                (sx * HEADLIGHT_X, Y_FRONT - 0.040, HEADLIGHT_Z), mats["chrome"], coll,
                axis="Y", parent=root, bevel=0.006)

    # front bumper with skid plate and plate area
    add_box("VEH_GWAGON_01_Bumper_F", (1.90, 0.16, 0.20), (0.0, Y_FRONT - 0.08, 0.60),
            mats["trim"], coll, parent=root, bevel=0.03)
    add_box("VEH_GWAGON_01_Skid_F", (0.70, 0.05, 0.12), (0.0, Y_FRONT - 0.045, 0.56),
            mats["chrome"], coll, parent=root, bevel=0.012)
    add_box("VEH_GWAGON_01_Plate_F", (0.46, 0.02, 0.11), (0.0, Y_FRONT - 0.025, 0.72),
            mats["plate"], coll, parent=root, bevel=0.004)

    # ---------------- greenhouse, glass, roof ----------------
    cab_w = 2 * BODY_HALF_W - 0.08
    # dark interior volume so the glass reads as darkness (M-07, D-006 no driver)
    add_box("VEH_GWAGON_01_Interior", (cab_w - 0.20, 2.50, 0.58), (0.0, -0.85, 1.56),
            mats["interior"], coll, parent=root, bevel=0.0)
    # roof
    add_box("VEH_GWAGON_01_Roof", (cab_w + 0.02, 2.78, 0.075), (0.0, -0.94, 1.90),
            mats["paint"], coll, parent=root, bevel=0.03)
    # pillars and belt rail
    for sx in (-1.0, 1.0):
        side = "R" if sx > 0 else "L"
        # A pillar (windshield side) - sloped
        add_box("VEH_GWAGON_01_APillar_" + side, (0.07, 0.09, 0.74),
                (sx * (cab_w / 2.0 - 0.025), 0.72, 1.57), mats["paint"], coll,
                parent=root, bevel=0.02, rot=(math.radians(21.0), 0.0, 0.0))
        # B pillar
        add_box("VEH_GWAGON_01_BPillar_" + side, (0.06, 0.11, 0.64),
                (sx * (cab_w / 2.0 - 0.02), -0.42, 1.57), mats["paint"], coll,
                parent=root, bevel=0.02)
        # C pillar (thick rear quarter)
        add_box("VEH_GWAGON_01_CPillar_" + side, (0.06, 0.22, 0.64),
                (sx * (cab_w / 2.0 - 0.02), -1.92, 1.57), mats["paint"], coll,
                parent=root, bevel=0.02)
        # door seam lines (thin black strips)
        for y in (0.86, -0.22, -1.30):
            add_box("VEH_GWAGON_01_Seam_%s_%+.2f" % (side, y), (0.008, 0.014, 0.76),
                    (sx * (BODY_HALF_W + 0.001), y, 1.00), mats["trim"], coll,
                    parent=root, bevel=0.0)
        # door handles
        for y in (0.42, -0.90):
            add_box("VEH_GWAGON_01_Handle_%s_%+.2f" % (side, y), (0.03, 0.16, 0.035),
                    (sx * (BODY_HALF_W + 0.015), y, 1.14), mats["chrome"], coll,
                    parent=root, bevel=0.01)
        # side glass (slightly proud dark glass)
        add_box("VEH_GWAGON_01_GlassSide_%s_F" % side, (0.018, 1.10, 0.52),
                (sx * (cab_w / 2.0 + 0.004), 0.20, 1.58), mats["glass"], coll,
                parent=root, bevel=0.006)
        add_box("VEH_GWAGON_01_GlassSide_%s_R" % side, (0.018, 1.18, 0.52),
                (sx * (cab_w / 2.0 + 0.004), -1.06, 1.58), mats["glass"], coll,
                parent=root, bevel=0.006)
        # roof rails (top = 1.97 m)
        for sy in (0.0,):
            add_cyl("VEH_GWAGON_01_RoofRail_" + side, 0.028, 2.40,
                    (sx * 0.70, -0.98, 1.942), mats["trim"], coll, axis="Y",
                    parent=root, segments=16, bevel=0.008)
            for y in (0.15, -0.98, -2.10):
                add_box("VEH_GWAGON_01_RoofRailFoot_%s_%+.2f" % (side, y),
                        (0.06, 0.10, 0.06), (sx * 0.70, y, 1.925), mats["trim"], coll,
                        parent=root, bevel=0.01)
        # wing mirrors (outer edge at 1.98 / 2 = 0.99)
        add_box("VEH_GWAGON_01_Mirror_" + side, (0.12, 0.13, 0.17),
                (sx * (WIDTH / 2.0 - 0.06), 0.78, 1.36), mats["paint"], coll,
                parent=root, bevel=0.035)
        add_box("VEH_GWAGON_01_MirrorArm_" + side, (0.06, 0.05, 0.05),
                (sx * (BODY_HALF_W + 0.025), 0.80, 1.32), mats["trim"], coll,
                parent=root, bevel=0.01)
        add_box("VEH_GWAGON_01_MirrorGlass_" + side, (0.008, 0.10, 0.13),
                (sx * (WIDTH / 2.0 - 0.005), 0.755, 1.36), mats["chrome"], coll,
                parent=root, bevel=0.0)
        # rear tail lights (vertical blocks at the rear corners)
        add_box("VEH_GWAGON_01_TailLight_" + side, (0.13, 0.03, 0.34),
                (sx * 0.79, Y_REAR - 0.005, 1.02), mats["tail"], coll, parent=root,
                bevel=0.02)
        # rear bumper ends
        add_box("VEH_GWAGON_01_Bumper_R_" + side, (0.40, 0.14, 0.18),
                (sx * 0.66, Y_REAR - 0.04, 0.58), mats["trim"], coll, parent=root,
                bevel=0.03)

    # windshield (sloped from y=0.95,z=1.24 to y=0.44,z=1.90)
    ws_len = math.hypot(0.51, 0.66)
    ws = add_box("VEH_GWAGON_01_GlassWindshield", (cab_w - 0.12, 0.018, ws_len + 0.02),
                 (0.0, 0.695, 1.57), mats["glass"], coll, parent=root, bevel=0.006,
                 rot=(math.radians(37.7), 0.0, 0.0))
    # windshield frame surround (paint strip under glass edge)
    add_box("VEH_GWAGON_01_Cowl", (cab_w + 0.02, 0.16, 0.06), (0.0, 0.96, 1.245),
            mats["paint"], coll, parent=root, bevel=0.02)
    # rear window (near vertical) and rear door
    add_box("VEH_GWAGON_01_GlassRear", (cab_w - 0.22, 0.02, 0.50),
            (0.0, Y_REAR + 0.005, 1.58), mats["glass"], coll, parent=root, bevel=0.006)
    # rear lower door, hinges and spare wheel cover (total length 4.87)
    add_box("VEH_GWAGON_01_Tailgate", (cab_w + 0.01, 0.06, 0.78),
            (0.0, Y_REAR - 0.005, 0.84), mats["paint"], coll, parent=root, bevel=0.025)
    add_cyl("VEH_GWAGON_01_SpareCover", 0.37, 0.20, (0.045, Y_REAR - 0.075, 1.02),
            mats["paint"], coll, axis="Y", parent=root, segments=40, bevel=0.05)
    add_cyl("VEH_GWAGON_01_SpareRing", 0.30, 0.015, (0.045, Y_REAR - 0.168, 1.02),
            mats["trim"], coll, axis="Y", parent=root, segments=40, bevel=0.005)
    add_box("VEH_GWAGON_01_Plate_R", (0.46, 0.02, 0.11), (-0.52, Y_REAR - 0.045, 0.70),
            mats["plate"], coll, parent=root, bevel=0.004)
    add_cyl("VEH_GWAGON_01_Exhaust", 0.035, 0.22, (-0.62, Y_REAR - 0.03, 0.42),
            mats["chrome"], coll, axis="Y", parent=root, segments=16, bevel=0.004)

    # ---------------- wheels (separate, origin at each wheel centre) ----------------
    for name, x, y in (
        ("VEH_GWAGON_01_Wheel_FL", -TRACK / 2.0, AXLE_F),
        ("VEH_GWAGON_01_Wheel_FR", TRACK / 2.0, AXLE_F),
        ("VEH_GWAGON_01_Wheel_RL", -TRACK / 2.0, AXLE_R),
        ("VEH_GWAGON_01_Wheel_RR", TRACK / 2.0, AXLE_R),
    ):
        build_wheel(name, (x, y, TIRE_RADIUS), mats, coll, root, 1.0 if x > 0 else -1.0)

    # ---------------- headlight helpers for shot builds ----------------
    for sx, side in ((-1.0, "L"), (1.0, "R")):
        e = bpy.data.objects.new("VEH_GWAGON_01_HeadlightAnchor_" + side, None)
        e.empty_display_type = "SPHERE"
        e.empty_display_size = 0.08
        e.location = Vector((sx * HEADLIGHT_X, Y_FRONT + 0.02, HEADLIGHT_Z))
        e.parent = root
        e["light_type"] = "HEADLIGHT_5500K"
        coll.objects.link(e)
    for sx, side in ((-1.0, "L"), (1.0, "R")):
        e = bpy.data.objects.new("VEH_GWAGON_01_TailAnchor_" + side, None)
        e.empty_display_type = "SPHERE"
        e.empty_display_size = 0.06
        e.location = Vector((sx * 0.79, Y_REAR - 0.08, 1.02))
        e.parent = root
        coll.objects.link(e)

    return root


# --------------------------------------------------------------------------
# Measurement, studio previews and CLI (gwagon_blockout_studio.py)
# --------------------------------------------------------------------------
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402

_HERE = _os.path.dirname(_os.path.abspath(__file__))
if _HERE not in _sys.path:
    _sys.path.insert(0, _HERE)
from gwagon_blockout_studio import main, measure, render_previews  # noqa: E402,F401


if __name__ == "__main__":
    sys.exit(main())
