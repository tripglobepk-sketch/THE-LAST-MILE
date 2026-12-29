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


def add_bloom(scene, threshold=1.0, size=7, mix=-0.25):
    """Compositor glare (BLOOM) for hot light cores: headlights, lamps, arcs.

    Keeps glow local to the sources (QUALITY_STANDARDS A-02); does not wash
    the frame. Render layers -> Glare (BLOOM) -> Composite.
    """
    scene.use_nodes = True
    nt = scene.node_tree
    nodes, links = nt.nodes, nt.links
    for n in list(nodes):
        nodes.remove(n)
    rl = nodes.new("CompositorNodeRLayers")
    glare = nodes.new("CompositorNodeGlare")
    glare.name = "Glare_Bloom"
    glare.glare_type = "BLOOM"
    glare.quality = "HIGH"
    if hasattr(glare, "threshold"):
        glare.threshold = float(threshold)
    if hasattr(glare, "size"):
        glare.size = int(size)
    if hasattr(glare, "mix"):
        glare.mix = float(mix)
    comp = nodes.new("CompositorNodeComposite")
    links.new(rl.outputs["Image"], glare.inputs["Image"])
    links.new(glare.outputs["Image"], comp.inputs["Image"])
    return glare


def place_object(obj, station, lateral, height=0.0):
    """Move an object to a road station; rotates +Y-forward assets to heading."""
    obj.location = world_pos(station, lateral, height)
    obj.rotation_euler = (0.0, 0.0, heading_z(station))
    return obj
