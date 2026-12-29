"""THE LAST MILE — corridor geometry helpers (Agent 1).

Mesh builders for the Blackpine Corridor look-dev kit: road ribbons, lane
markings, reflector posts, procedural conifers, forest scatter and rain
streaks. Materials and world placement come from corridor_base.py.
"""
from __future__ import annotations

import math
import random

import bmesh
import bpy
from mathutils import Matrix, Vector

from corridor_base import (_bsdf, _mat, _set, conifer_materials, heading_z,
                           rain_material, road_paint_material, world_pos)


def road_ribbon(name, station0, station1, step, lateral_center, half_width,
                z_offset, material, collection, uv_tile=4.0, parent=None):
    """Mesh ribbon that follows the road corridor (through world_helper)."""
    stations = []
    s = float(station0)
    while s < station1 - 1e-6:
        stations.append(s)
        s += step
    stations.append(float(station1))
    mesh = bpy.data.meshes.new(name)
    verts, faces, uvs = [], [], []
    for s in stations:
        for lat in (lateral_center - half_width, lateral_center + half_width):
            p = world_pos(s, lat, z_offset)
            verts.append((p.x, p.y, p.z))
            uvs.append(((lat - lateral_center + half_width) / uv_tile, 0.0))
    for i in range(len(stations) - 1):
        a = 2 * i
        faces.append((a, a + 1, a + 3, a + 2))
    for i in range(len(stations)):
        uvs[2 * i] = (0.0, stations[i] / uv_tile)
        uvs[2 * i + 1] = ((2 * half_width) / uv_tile, stations[i] / uv_tile)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    uv_layer = mesh.uv_layers.new(name="UVMap")
    for poly in mesh.polygons:
        poly.use_smooth = True
        for li in poly.loop_indices:
            vi = mesh.loops[li].vertex_index
            uv_layer.data[li].uv = uvs[vi]
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    if material is not None:
        obj.data.materials.append(material)
    if parent is not None:
        obj.parent = parent
    return obj


def _strip_mesh(name, station0, station1, lateral, width, z_offset, material,
                collection, dash=None, gap=None):
    """Flat strip (lane line) following the corridor; optional dashes."""
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")

    def seg(sa, sb):
        p0 = world_pos(sa, lateral - width / 2, z_offset)
        p1 = world_pos(sa, lateral + width / 2, z_offset)
        p2 = world_pos(sb, lateral + width / 2, z_offset)
        p3 = world_pos(sb, lateral - width / 2, z_offset)
        v = [bm.verts.new(p) for p in (p0, p1, p2, p3)]
        f = bm.faces.new(v)
        for loop, tc in zip(f.loops, ((0, sa), (1, sa), (1, sb), (0, sb))):
            loop[uv_layer].uv = tc
        return f

    if dash is None:
        # subdivide every 4 m so the strip follows the curve
        s = float(station0)
        while s < station1 - 1e-6:
            sb = min(s + 4.0, station1)
            seg(s, sb)
            s = sb
    else:
        s = float(station0)
        while s < station1:
            sb = min(s + dash, station1)
            seg(s, sb)
            s += dash + (gap or 0.0)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    obj.data.materials.append(material)
    return obj


def road_markings(collection, station0, station1, centre_dash=3.0, centre_gap=6.0,
                  edge_lateral=3.5, edge_width=0.12, centre_width=0.13,
                  z_offset=0.006):
    """Broken white centre line and solid white edge lines (PROJECT_BIBLE 7.2)."""
    paint = road_paint_material()
    out = []
    out.append(_strip_mesh("ENV_HWY_Line_Centre", station0, station1, 0.0,
                           centre_width, z_offset, paint, collection,
                           dash=centre_dash, gap=centre_gap))
    for sign, side in ((-1.0, "L"), (1.0, "R")):
        out.append(_strip_mesh("ENV_HWY_Line_Edge_" + side, station0, station1,
                               sign * edge_lateral, edge_width, z_offset, paint,
                               collection))
    return out


def reflector_post(name, station, lateral, collection, height=1.02):
    """Roadside reflector post: white post with an amber reflector near the top."""
    post_mat = _mat("MAT_ENV_ReflectorPost_White")
    _set(_bsdf(post_mat), base=(0.60, 0.60, 0.58), metallic=0.0, rough=0.4, coat=0.4)
    refl_mat = _mat("MAT_ENV_Reflector_Amber")
    _set(_bsdf(refl_mat), base=(0.65, 0.30, 0.03), metallic=0.0, rough=0.25)
    _bsdf(refl_mat).inputs["Emission Color"].default_value = (1.0, 0.38, 0.04, 1.0)
    _bsdf(refl_mat).inputs["Emission Strength"].default_value = 2.5

    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector((0.09, 0.045, height)), verts=bm.verts)
    bmesh.ops.translate(bm, vec=Vector((0, 0, height / 2)), verts=bm.verts)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    p = world_pos(station, lateral, 0.0)
    obj.location = p
    obj.rotation_euler = (0.0, 0.0, heading_z(station))
    collection.objects.link(obj)
    obj.data.materials.append(post_mat)

    rmesh = bpy.data.meshes.new(name + "_Reflector")
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector((0.07, 0.05, 0.13)), verts=bm.verts)
    bm.to_mesh(rmesh)
    bm.free()
    robj = bpy.data.objects.new(name + "_Reflector", rmesh)
    robj.location = p + Vector((0.0, 0.0, height - 0.14))
    robj.rotation_euler = obj.rotation_euler
    robj.parent = obj
    robj.matrix_parent_inverse = obj.matrix_world.inverted()
    robj.location = Vector((0.0, 0.0, height - 0.14))
    robj.rotation_euler = (0.0, 0.0, 0.0)
    collection.objects.link(robj)
    robj.data.materials.append(refl_mat)
    return obj


# --------------------------------------------------------------------------
# Conifers
# --------------------------------------------------------------------------
def conifer(name, base, height, spread, seed, collection, bark, needles,
            tiers=8, segments=14):
    """One procedural conifer: tapered trunk + stacked needle tiers.

    Built as a single mesh object. Deterministic per seed. `base` = ground point.
    """
    rng = random.Random(seed)
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    mat_index = {0: 0, 1: 1}

    # trunk
    ret = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=10,
                                radius1=0.022 * height, radius2=0.004 * height,
                                depth=height * 0.94)
    for v in ret["verts"]:
        v.co.z += height * 0.47
    for f in bm.faces:
        f.material_index = 0

    # needle tiers: cones whose apex is the top of the tree
    for i in range(tiers):
        t = i / max(1, tiers - 1)                  # 0 = lowest tier, 1 = top
        z_base = height * (0.16 + 0.66 * t)
        tier_h = height * (0.30 - 0.10 * t)
        radius = spread * (1.0 - 0.82 * t) * rng.uniform(0.88, 1.12)
        ret = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segments,
                                    radius1=radius, radius2=spread * 0.03,
                                    depth=tier_h)
        rot = Matrix.Rotation(rng.uniform(0, math.tau), 4, "Z")
        scl = Matrix.Diagonal((rng.uniform(0.88, 1.12), rng.uniform(0.88, 1.12), 1.0, 1.0))
        mat = Matrix.Translation(Vector((rng.uniform(-0.02, 0.02) * radius,
                                         rng.uniform(-0.02, 0.02) * radius,
                                         z_base + tier_h * 0.42))) @ rot @ scl
        bmesh.ops.transform(bm, matrix=mat, verts=ret["verts"])
        for f in bm.faces:
            if all(v in ret["verts"] for v in f.verts):
                f.material_index = 1
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.location = Vector(base)
    obj.rotation_euler = (0.0, 0.0, rng.uniform(0, math.tau))
    collection.objects.link(obj)
    obj.data.materials.append(bark)
    obj.data.materials.append(needles)
    for p in obj.data.polygons:
        p.use_smooth = False
    return obj


def forest_strip(corridor_station0, corridor_station1, collection, side,
                 spacing=3.2, lateral_near=7.5, lateral_far=42.0, seed=7,
                 height_range=(22.0, 38.0), skip_prob=0.12):
    """Scatter conifers along one side of the road.

    side: 'L' (negative lateral) or 'R' (positive lateral).
    Returns the list of tree objects.
    """
    rng = random.Random(seed)
    bark, needles = conifer_materials()
    sign = -1.0 if side == "L" else 1.0
    trees = []
    s = float(corridor_station0)
    k = 0
    while s < corridor_station1:
        if rng.random() >= skip_prob:
            lat = sign * (lateral_near + (lateral_far - lateral_near) * (rng.random() ** 1.4))
            h = rng.uniform(*height_range)
            spread = h * rng.uniform(0.16, 0.22)
            base = world_pos(s, lat, 0.0)
            base.z -= 0.4
            trees.append(conifer("ENV_CONIFER_%s_%04d" % (side, k), base, h, spread,
                                 rng.randint(0, 10 ** 6), collection, bark, needles))
            k += 1
        s += spacing * rng.uniform(0.55, 1.5)
    # second, denser row closer to the verge, smaller trees
    s = float(corridor_station0)
    while s < corridor_station1:
        if rng.random() >= max(skip_prob, 0.25):
            lat = sign * (lateral_near - 1.5 + rng.uniform(0.0, 5.0))
            h = rng.uniform(12.0, 22.0)
            spread = h * rng.uniform(0.17, 0.23)
            base = world_pos(s, lat, 0.0)
            base.z -= 0.4
            trees.append(conifer("ENV_CONIFER_%s_under_%04d" % (side, k), base, h, spread,
                                 rng.randint(0, 10 ** 6), collection, bark, needles,
                                 tiers=7, segments=12))
            k += 1
        s += spacing * rng.uniform(1.0, 2.2)
    return trees


# --------------------------------------------------------------------------
# Rain, fog, lights, camera
# --------------------------------------------------------------------------
def rain_streaks(collection, origin, extent=(8.0, 12.0, 9.0), count=1600, seed=3,
                 length=0.42, width=0.006, slant=(0.05, 0.0), material=None,
                 direction_deg=0.0):
    """One mesh with `count` thin streaks inside a box centred on origin.

    extent = (half_x, half_y, height) in world axes. Slant = (dx, dy) per metre
    of fall (wind). Returns the object.
    """
    rng = random.Random(seed)
    mat = material or rain_material()
    mesh = bpy.data.meshes.new("FX_Rain_Streaks")
    bm = bmesh.new()
    ang = math.radians(direction_deg)
    ca, sa = math.cos(ang), math.sin(ang)
    for _ in range(count):
        x = (rng.random() * 2 - 1) * extent[0]
        y = (rng.random() * 2 - 1) * extent[1]
        z = rng.random() * extent[2]
        L = length * rng.uniform(0.65, 1.3)
        w = width * rng.uniform(0.7, 1.4)
        # streak falls from (x,y,z+L) to (x+slant.x*L, y+slant.y*L, z)
        top = Vector((x + slant[0] * L, y + slant[1] * L, z + L))
        bot = Vector((x, y, z))
        side = Vector((w * ca, w * sa, 0.0))
        v = [bm.verts.new(origin + top - side), bm.verts.new(origin + top + side),
             bm.verts.new(origin + bot + side), bm.verts.new(origin + bot - side)]
        bm.faces.new(v)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new("FX_Rain_Streaks", mesh)
    collection.objects.link(obj)
    obj.data.materials.append(mat)
    return obj
