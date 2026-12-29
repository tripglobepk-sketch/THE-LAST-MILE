"""THE LAST MILE — corridor light, camera and render helpers (Agent 1).

World fog volume, camera, spot/point/sun lights, cycle render settings,
compositor bloom and object placement for the Blackpine Corridor look-dev kit.
"""
from __future__ import annotations

import math

import bpy
from mathutils import Vector

from corridor_base import heading_z, world_pos


def set_world_fog(scene, density=0.012, color=(0.78, 0.84, 0.95),
                  sky_color=(0.004, 0.007, 0.014), sky_strength=0.7,
                  anisotropy=0.55, volume_color=None):
    """Night world: dim sky + homogeneous volume scatter = fog everywhere."""
    world = bpy.data.worlds.new("WORLD_Blackpine_Night")
    world.use_nodes = True
    nt = world.node_tree
    nodes, links = nt.nodes, nt.links
    bg = nodes["Background"]
    bg.inputs["Color"].default_value = (*sky_color, 1.0)
    bg.inputs["Strength"].default_value = sky_strength
    vol = nodes.new("ShaderNodeVolumeScatter")
    vol.name = "Volume_Fog"
    vol.inputs["Color"].default_value = (*color, 1.0)
    vol.inputs["Density"].default_value = density
    vol.inputs["Anisotropy"].default_value = anisotropy
    out = nodes["World Output"]
    links.new(vol.outputs["Volume"], out.inputs["Volume"])
    scene.world = world
    return world


def make_camera(scene, name, location, target, lens=30.0, fstop=2.8,
                focus_point=None, collection=None, sensor_width=36.0):
    cam_data = bpy.data.cameras.new(name)
    cam_data.lens = lens
    cam_data.sensor_width = sensor_width
    cam_data.dof.use_dof = True
    cam_data.dof.aperture_fstop = fstop
    cam_data.dof.aperture_blades = 7
    cam = bpy.data.objects.new(name, cam_data)
    cam.location = Vector(location)
    cam.rotation_euler = (Vector(target) - Vector(location)).to_track_quat("-Z", "Y").to_euler()
    if focus_point is not None:
        cam_data.dof.focus_distance = max(0.3, (Vector(focus_point) - Vector(location)).length)
    if collection is not None:
        collection.objects.link(cam)
    else:
        scene.collection.objects.link(cam)
    scene.camera = cam
    return cam


def add_spot(scene, name, location, direction, energy, color=(0.88, 0.93, 1.0),
             size_deg=60.0, blend=0.65, radius=0.09, collection=None, parent=None):
    data = bpy.data.lights.new(name, "SPOT")
    data.energy = float(energy)
    data.color = color
    data.spot_size = math.radians(size_deg)
    data.spot_blend = blend
    data.shadow_soft_size = radius
    ob = bpy.data.objects.new(name, data)
    ob.location = Vector(location)
    ob.rotation_euler = Vector(direction).to_track_quat("-Z", "Y").to_euler()
    (collection or scene.collection).objects.link(ob)
    if parent is not None:
        ob.parent = parent
    return ob


def add_point(scene, name, location, energy, color=(1.0, 0.05, 0.03), radius=0.05,
              collection=None, parent=None):
    data = bpy.data.lights.new(name, "POINT")
    data.energy = float(energy)
    data.color = color
    data.shadow_soft_size = radius
    ob = bpy.data.objects.new(name, data)
    ob.location = Vector(location)
    (collection or scene.collection).objects.link(ob)
    if parent is not None:
        ob.parent = parent
    return ob


def add_sun(scene, name, strength, color=(0.55, 0.68, 1.0), rotation_deg=(55.0, 0.0, 140.0),
            angle_deg=8.0):
    data = bpy.data.lights.new(name, "SUN")
    data.energy = float(strength)
    data.color = color
    data.angle = math.radians(angle_deg)
    ob = bpy.data.objects.new(name, data)
    ob.rotation_euler = tuple(math.radians(v) for v in rotation_deg)
    scene.collection.objects.link(ob)
    return ob


def configure_render(scene, res=(960, 540), samples=32, exposure=0.0, denoise=True):
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = int(samples)
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.03
    scene.cycles.use_denoising = bool(denoise)
    scene.cycles.max_bounces = 6
    scene.cycles.diffuse_bounces = 3
    scene.cycles.glossy_bounces = 3
    scene.cycles.transmission_bounces = 4
    scene.cycles.volume_bounces = 1
    scene.cycles.transparent_max_bounces = 8
    scene.cycles.sample_clamp_indirect = 8.0
    scene.render.resolution_x, scene.render.resolution_y = res
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.view_settings.exposure = float(exposure)
    scene.render.fps = 24


def add_film_finish(scene, bloom=None, fog_glow=None, dispersion=0.0,
                    distort=0.0, vignette=0.0, grain=0.0):
    """Real-camera finish: glare, then lens CA / distortion, vignette, grain.

    bloom / fog_glow: dicts of Glare settings {"threshold": 1.0, "size": 6,
    "mix": -0.60}. mix -1 = no effect, 0 = 50/50, +1 = effect only.
    dispersion = chromatic aberration (0.0..0.05), distort = lens barrel
    (negative = pincushion), vignette = 0..1 (0 = off), grain = 0..1.
    Render Layers -> [Glare BLOOM] -> [Glare FOG_GLOW] -> Lens Distortion
    -> vignette -> grain -> Composite.
    """
    scene.use_nodes = True
    nt = scene.node_tree
    nodes, links = nt.nodes, nt.links
    for n in list(nodes):
        nodes.remove(n)
    rl = nodes.new("CompositorNodeRLayers")
    cur = rl.outputs["Image"]

    for name, kind, cfg in (("Glare_Bloom", "BLOOM", bloom),
                            ("Glare_FogGlow", "FOG_GLOW", fog_glow)):
        if not cfg:
            continue
        g = nodes.new("CompositorNodeGlare")
        g.name = name
        g.label = name
        g.glare_type = kind
        g.quality = "HIGH"
        for attr in ("threshold", "size", "mix"):
            if hasattr(g, attr) and attr in cfg:
                setattr(g, attr, type(getattr(g, attr))(cfg[attr]))
        links.new(cur, g.inputs["Image"])
        cur = g.outputs["Image"]

    if dispersion > 0.0 or distort != 0.0:
        ld = nodes.new("CompositorNodeLensdist")
        ld.name = "Lens_Distortion"
        ld.use_fit = True
        for key, val in (("Distortion", distort), ("Dispersion", dispersion)):
            if key in ld.inputs:
                ld.inputs[key].default_value = float(val)
            elif hasattr(ld, key.lower()):
                setattr(ld, key.lower(), float(val))
        links.new(cur, ld.inputs["Image"])
        cur = ld.outputs["Image"]

    if vignette > 0.0:
        w = scene.render.resolution_x
        ellipse = nodes.new("CompositorNodeEllipseMask")
        ellipse.name = "Vignette_Mask"
        ellipse.mask_width = 0.98
        ellipse.mask_height = 0.98
        ellipse.mask_type = "ADD"
        blur = nodes.new("CompositorNodeBlur")
        blur.name = "Vignette_Blur"
        blur.filter_type = "GAUSS"
        bw = max(16, int(w * 0.11))
        if blur.use_relative:
            blur.factor_x = 11.0
            blur.factor_y = 11.0
        else:
            blur.size_x, blur.size_y = bw, bw
        links.new(ellipse.outputs["Mask"], blur.inputs["Image"])
        mul = nodes.new("CompositorNodeMixRGB")
        mul.name = "Vignette_Mul"
        mul.blend_type = "MULTIPLY"
        mul.inputs["Fac"].default_value = 1.0
        links.new(cur, mul.inputs[1])
        links.new(blur.outputs["Image"], mul.inputs[2])
        mixv = nodes.new("CompositorNodeMixRGB")
        mixv.name = "Vignette_Amount"
        mixv.inputs["Fac"].default_value = float(max(0.0, min(1.0, vignette)))
        links.new(cur, mixv.inputs[1])
        links.new(mul.outputs["Image"], mixv.inputs[2])
        cur = mixv.outputs["Image"]

    if grain > 0.0:
        # fine image noise from a legacy CLOUDS texture, blended softly
        tex = bpy.data.textures.get("FX_FilmGrain") or bpy.data.textures.new(
            "FX_FilmGrain", "CLOUDS")
        tex.noise_scale = 0.004
        tex.noise_depth = 0
        tn = nodes.new("CompositorNodeTexture")
        tn.name = "Grain_Texture"
        tn.texture = tex
        gm = nodes.new("CompositorNodeMixRGB")
        gm.name = "Grain_Mix"
        gm.blend_type = "OVERLAY"
        gm.inputs["Fac"].default_value = float(max(0.0, min(1.0, grain)))
        links.new(cur, gm.inputs[1])
        links.new(tn.outputs["Color"], gm.inputs[2])
        cur = gm.outputs["Image"]

    comp = nodes.new("CompositorNodeComposite")
    links.new(cur, comp.inputs["Image"])
    return comp


def add_bloom(scene, threshold=1.0, size=7, mix=-0.25):
    """Compositor glare (BLOOM) for hot light cores: headlights, lamps, arcs.

    Keeps glow local to the sources (QUALITY_STANDARDS A-02); does not wash
    the frame. Render layers -> Glare (BLOOM) -> Composite.
    """
    return add_film_finish(scene, bloom={"threshold": threshold, "size": size,
                                         "mix": mix})


def add_fog_glow(scene, threshold=1.5, size=7, mix=-0.80):
    """Soft wide halo around very hot sources (wet air scatter)."""
    return add_film_finish(scene, fog_glow={"threshold": threshold,
                                           "size": size, "mix": mix})


def place_object(obj, station, lateral, height=0.0):
    """Move an object to a road station; rotates +Y-forward assets to heading."""
    obj.location = world_pos(station, lateral, height)
    obj.rotation_euler = (0.0, 0.0, heading_z(station))
    return obj
