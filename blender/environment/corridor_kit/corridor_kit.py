"""THE LAST MILE — BLACKPINE CORRIDOR look-dev kit (Agent 1).

Reusable Blender building blocks for night-road look development and shot
blocking. Every on-road object is placed through Agent 2's official world helper
(`scripts/scene_generation/world_helper.py`), never with hard-coded world
coordinates (docs/architecture/WORLD_LAYOUT.md 5).

This module is the public facade. It re-exports three parts:
  * corridor_base.py  — repo paths, world placement, PBR materials
                        (wet asphalt from CC0 PBR maps TEX_ASPHALT_02 + puddle
                        mask, paint, gravel, forest floor, conifer, rain)
  * corridor_geom.py  — road ribbon, markings, reflector posts, procedural
                        conifers + forest strip, rain streaks
  * corridor_fx.py    — world fog volume, camera, spot/point/sun lights,
                        Cycles render settings, compositor bloom, placement

Not a shot builder on its own: shot scripts (blender/shots/<SHOT>/) call it.
All materials are procedural or use files under assets/textures/ (never in git).
"""
from corridor_base import *  # noqa: F401,F403
from corridor_base import (_bsdf, _mat, _set, conifer_materials, heading_z,  # noqa: F401
                           local_to_world, rain_material, road_paint_material,
                           world_pos)
from corridor_geom import (_strip_mesh, conifer, forest_strip, rain_streaks,  # noqa: F401
                           reflector_post, road_markings, road_ribbon)
from corridor_fx import (add_bloom, add_film_finish, add_fog_glow,  # noqa: F401
                        add_point, add_spot, add_sun, configure_render,
                        make_camera, place_object, set_world_fog)
from corridor_trees import (fir_library_available, load_fir_meshes,  # noqa: F401
                           real_forest_strip)
