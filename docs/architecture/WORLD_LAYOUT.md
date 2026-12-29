# THE LAST MILE — WORLD LAYOUT (BLACKPINE CORRIDOR)

| Field | Value |
|---|---|
| Owner | Agent 2 — Technical Director |
| Status | Implemented (Mission 1, T-004). Portal and environment dressing still placeholders |
| Code | `scripts/scene_generation/world_helper.py`, `scripts/scene_generation/build_master_corridor.py` |
| Scene | `MASTER_BLACKPINE_CORRIDOR` (built to `build/layout/`, never committed) |
| Applies to | All 12 shots |

---

## 1. One coordinate frame for the film

Every on-road object in every shot is placed in **road station space**:

```
world(station, lateral_offset, height)
```

| Parameter | Unit | Meaning |
|---|---|---|
| `station` | m | Distance along the road centreline from the start of S01. Station 0 is the world origin. |
| `lateral_offset` | m | Offset from the centreline, **+ = to the right** of the direction of travel |
| `height` | m | Height above the asphalt surface (Z) |

The helper integrates a curvature profile at 0.5 m steps, so station is true arc
length along the road (self-test: walking 1 m station steps covers 1300.01 m).

Axes: metric, 1 BU = 1 m, Z up, road faces **+Y at rest** (heading 0° at station 0).
Agreement with `TECHNICAL_SPECIFICATION.md` §3 and `DECISIONS.md` D-011.

## 2. Corridor geometry (fictional, documented)

| Station range | Curve | Radius |
|---|---|---|
| 0–150 | straight | — |
| 150–330 | gentle right | 1200 m |
| 330–600 | straight | — |
| 600–780 | gentle left | 1500 m |
| 780–1000 | very gentle right | 1800 m |
| 1000–1180 | gentle left into the portal | 1400 m |
| 1180–1300 | straight through the portal | — |

Height: flat to station 900, then a 0.7 % climb to the portal (+2.10 m at station
1200), then flat. This matches `SHOT_LIST.md` S11 ("the road climbs very slightly
toward the tunnel").

| Constant | Value |
|---|---|
| Corridor length | 1300 m (road model ends 100 m inside the tunnel) |
| Tunnel portal | station 1200 |
| Lane width | 3.5 m |
| Asphalt width (two lanes + edge strip) | 8.5 m |
| Shoulder width | 1.5 m |

## 3. Shot station map (from `SHOT_LIST.md`, verified by code)

`python3 scripts/scene_generation/world_helper.py --check-shot-list SHOT_LIST.md`
reads the station ranges out of `SHOT_LIST.md` and confirms they are inside the
corridor. Result at Mission 1: **PASSED** (all ranges 0–1200).

| Shot | Station range | Camera station note |
|---|---|---|
| S01_OPENING_DRIVE | 0–180 | aerial, 25 m behind / 12 m right, 28 m → 16 m high |
| S02_THE_BLACK_WAGON | 180–260 | tracking car, 0.55 m high, 2.5–3.5 m lateral |
| S03_SOMETHING_FOLLOWS | 260–420 | aerial 14 m high, 60 m behind, 25 m lateral |
| S04_THE_FOREST_PARTS | 380–480 | verge, 0.4 m high, 3 m outside the asphalt |
| S05_DEBRIS_STORM | 470–560 | 0.25 m high, 2.2 m right of the car |
| S06_ROADSIDE_CARNAGE | 560–640 | static shoulder, 1.3 m high, station 520 |
| S07_THE_WANDERER | 640–700 | on the bonnet, 1.35 m high |
| S08_IMPACT | 700–720 | static profile, station 710, 18 m lateral, 1.1 m high |
| S09_BLOOD_AND_RAIN | 720–830 | rear-quarter, 4 m behind, 2.5 m left, 1.6 m high |
| S10_HIGHWAY_BREAKS | 830–930 | static, station 830, 0.5 m high, 4 m left |
| S11_THE_LAST_MILE | 930–1200 | hillside, 4 m above road, 30 m right |
| S12_TITLE_CARD | 1165 → portal 1200 | static, 1.6 m high, 4 m right, 50 mm |

## 4. Master layout scene

`build_master_corridor.py` builds `MASTER_BLACKPINE_CORRIDOR` headless:

| Object | Purpose |
|---|---|
| `ENV_HWY_SPLINE_01` | Road centreline poly curve, 0.2 m above the asphalt |
| `ENV_HWY_ROAD_01` | Asphalt ribbon mesh (8.5 m wide) |
| `ENV_HWY_VERGE_L`, `ENV_HWY_VERGE_R` | Gravel shoulders, 1.5 m |
| `REF_STATION_0000` … `REF_STATION_1300` | Station markers every 50 m, `road_station` property |
| `ENV_TUNNEL_01_Placeholder` | Portal block-out at station 1200 (marked `tlm_placeholder`) |
| `CAM_MASTER_PREVIEW` | 32 mm camera at station 700, 1.8 m lateral, 1.6 m high |

The build writes `world_layout.json` (manifest) beside the `.blend`: corridor
constants, curvature/grade profiles, object names and the station marker list.

Materials are placeholders (`MAT_Asphalt_Placeholder`, `MAT_Gravel_Placeholder`,
`MAT_Rock_Placeholder`). Real PBR materials arrive with the environment build (D2-11).

## 5. Rules for shot builds

1. Never hard-code world coordinates for anything on the road corridor. Use the
   helper.
2. Station arithmetic must stay inside 0–1300. A station outside the corridor
   raises `ValueError` (fail loudly, do not clamp).
3. `lateral_offset` is signed (+ right). Left of the road is negative.
4. Shot scenes import the module, not the `.blend`:
   `sys.path.insert(0, ".../scripts/scene_generation"); import world_helper`.
   One shot `.blend` may not link to another shot `.blend` (spec §7.1).
5. `world_to_station(x, y)` exists for round-tripping imported assets back into
   station space. It is a nearest-sample search, so it is only as accurate as the
   0.5 m sampling.

## 6. Known limitations

- The curvature profile is invented for this film; it is not surveyed road
  geometry. Agent 1 can change it, but that changes every shot's world positions.
- The portal, terrain, forest and props are placeholders. S11/S12 need the real
  tunnel and rock face before any look development.
- The grade profile puts the portal 2.1 m above station 0. Vehicles and the
  camera must follow Z from the helper, not assume Z = 0.
