# CHAR_COLOSSUS_01 — CREATURE DESIGN SHEET (T-007)

| Field | Value |
|---|---|
| Owner | Agent 1 — Creative Director (design); Agent 2 (technical build after QG-A) |
| Version | 1.0, 2026-12-29 |
| Basis | `PROJECT_BIBLE.md` 6.2, `QUALITY_STANDARDS.md` S-05 / G-03 / C-05, `SHOT_LIST.md` S03–S06, S09–S11 |
| Blockout | `blender/characters/colossus/colossus_blockout.py` (built and measured, 2026-12-29) |
| Status | Design v1.0 for the animatic. Final sculpt, rig and materials follow after QG-A |

---

## 1. One-line pitch

The forest grew a body. A knuckle-walking titan of wet charcoal hide and pale
bark plates, 16 m at the shoulder, 20 m from snout to tail, small low head
carrying two faint amber points. It does not run at the car. It arrives.

## 2. Story function

| Shot | What the audience must feel | What the creature shows |
|---|---|---|
| S03 | Something enormous is behind us | Silhouette behind the treeline; canopy parts; eyes catch tail-light red |
| S04 | First full look; the forest is an obstacle it ignores | Bursts through the forest wall, braces, lowers its head |
| S05 | Its debris can kill us | Off-screen forelimbs rake the road |
| S06 | Its arm alone ruins a roadside stop | One-armed sweep through guardrail, sign, shelter, pole |
| S09 | It is on the road, above the car | Rises out of tire spray and smoke; one arm reaches |
| S10 | It breaks the ground | Two-fist slam; 6 m crater; second slam from the dust |
| S11 | It almost makes it | Lunge; forelimb caught at the portal edge, eyes in the gap |
| S12 | It is still there | One amber eye in dust and darkness |

## 3. Proportions (measured on the blockout)

| Dimension | Target | Blockout measured |
|---|---|---|
| Shoulder height (top of hump) | 16–18 m | **16.10 m** (body top 16.21 m) |
| Overall height incl. spine ridges | — | 21.36 m (ridges) |
| Length, snout to tail tip | 18–26 m | 20.51 m (tail drags on the ground) |
| Width across forelimbs | — | 14.1 m (fists at 7.0 m track) |
| Forelimb track (knuckle to knuckle) | 7.0 m | **7.0 m** |
| Knuckle reach in front of shoulder | — | about 7.0 m ahead of the hump |
| Standing height (hind legs) | 22–26 m | not posed in the blockout (rig pose) |
| Scale cues | 4–5× the G-Wagon height | 16.1 m vs 2.01 m car = 8× the car at the shoulder; knuckle mass 2.6 m wide vs 1.97 m car |

`COLOSSUS_SCALE_CHECK PASS` (shoulder 16–18 m, track 7.0 ± 0.3 m, body length
18–26 m, ground contact −0.10…+0.12 m; measured min z = −0.005).

The car-scale block (4.87 × 1.98 × 1.97 m) in `colossus_studio_side_scale.png`
sits at the forelimb and reaches just above the creature's knuckle mass.

## 4. Anatomy — the mass distribution is the design

Built as a skin-modifier skeleton; every vertex radius is a design decision:

| Joint | Position (m) | Radius (m) | Design note |
|---|---|---|---|
| Hump | (0, 2.8, 14.9) | 4.00 | the mountain: carries the shoulder silhouette |
| Chest | (0, 1.0, 11.6) | 3.50 | barrel chest between the arms |
| Waist | (0, −2.0, 8.4) | 2.70 | narrows, so the arms read as separate masses |
| Sacrum | (0, −5.0, 5.8) | 2.20 | sloped back into the tail |
| Neck base | (0, 5.2, 12.9) | 2.35 | short, low, thick |
| Head back → snout | (0, 7.0, 11.2) → (0, 9.5, 9.5) | 1.65 → 0.92 | **small head, set low between the shoulders, below the hump line** |
| Shoulder | (±3.5, 2.9, 13.4) | 2.85 | ball of the arm; rises above the hump in front view |
| Upper arm → elbow | (±5.1, 4.3, 10.8) → (±5.3, 5.4, 8.2) | 2.25 → 1.95 | elbows out, facing the camera in S04 |
| Forearm → wrist | (±4.4, 6.9, 4.6) → (±3.7, 8.3, 1.8) | 1.75 → 1.42 | pillar-thick columns |
| Fist → knuckles | (±3.5, 8.9, 1.18) → (±3.5, 9.8, 0.68) | 1.24 → 0.98 | knuckles on the ground; carry the front mass |
| Hip → knee → foot | (±2.6, −3.4, 7.8) → (±3.5, −0.4, 3.4) → (±3.0, −2.8, 0.30) | 2.75 → 1.95 → 1.12 | shorter hind legs, crouched; mostly in shadow |
| Tail | (0, −6.8, 4.6) → (0, −10.4, 1.1) | 1.35 → 0.42 | drags; adds 5 m to the silhouette |

**Silhouette rules**
1. The hump is the highest solid mass; the head never rises above it in the run.
2. The elbows sit wider than the shoulders. The front reads as an arch.
3. Fists are thicker than the head is long (2.5 m vs 2.4 m).
4. No neck. The head grows out from under the hump.
5. Tail on the ground in all fours; it lifts only on the S09 rise.

## 5. Surface design

| Layer | Where | Material (procedural, in the blockout) |
|---|---|---|
| Wet charcoal hide | whole body | `MAT_COLOSSUS_Hide_WetBark`: large-scale noise mottling between wet charcoal (0.016) and dry bark plate (0.070); roughness 0.28–0.78; coat 0.55, coat roughness 0.18; stretched grain bump (0.55 strength, 0.22 m distance) |
| Bark / bone ridges | spine sail, shoulders, elbows, brows, hips | `MAT_COLOSSUS_BoneRidge`: pale weathered 0.085/0.082/0.070, roughness 0.58, coat 0.4 |
| Moss / lichen | 4 clumps on the back and hump | `MAT_COLOSSUS_MossLichen`: 0.045/0.075/0.032, roughness 0.85 |
| Eyes | two, deep-set | `MAT_COLOSSUS_Eye_Amber`: emission (1.0, 0.46, 0.06) strength 14; only emissive element |
| Teeth | 5 fangs each side | bark material; small, in shadow until S09 |

**Branch-like bone ridges (the signature)**: a spine sail of five backward-leaning
cones, tallest at the hump (3.8 m tall, 0.85 m base), dropping to 1.3 m at the
tail base; per side a main shoulder branch (3.4 m), a fork and a rear branch,
an elbow spur, a hip spur and a brow ridge. The ridges are what the fog rims in
S03 and S04. In the final sculpt they become split, forked, bark-textured growth
rather than single cones.

**Amber eyes**: 0.17 m radius on the blockout (visible as glints at 60 m in S03
and as reflections in S09/S12). They should never be lit by anything but their
own emission plus a small catchlight.

## 6. Motion vocabulary (for the rig and animation)

| Move | Shots | Notes |
|---|---|---|
| Knuckle-run | S03, S04, S06, S09 | 2-beat diagonal gait; shoulders roll ±8°; hump lags; each knuckle strike is a 2.5 m fist, so dust and camera shake at contact (C-02) |
| Rise from the treeline | S03 tail, S09 mid | Hind legs push; hump rises last; head stays low until the shoulders are above the canopy line |
| One-arm sweep | S06, S09 | Right arm leads, shoulder rotates through, body counter-rotates; the other fist stays planted |
| Two-fist slam | S10 | Both arms lift together (anticipation 0.25 s), hammer down, chest drops; crater 6 m wide |
| Lunge / body check | S11 | Shoulder into the hillside; forelimb reaches through the portal opening |
| Roar | S03 tail, S12 | Low subsonic rumble building to one full roar; jaw opens 25–30°; head raises only here |

Secondary motion: moss/bark fringe, saliva/breath vapour, shed bark chips on
the big moves, tail drag with a lagging wave.

## 7. Shot-by-shot design notes

- **S03** — silhouette only. Ridges and hump break the canopy at 6.0 s. Eyes at
  the tail-light red. Do not show the full body.
- **S04** — first reveal. Camera is 0.4 m high: the creature's fists land 8–10 m
  away and the hump leaves the top of frame. Keep the right elbow in frame;
  it is the widest shape.
- **S06** — the face is never seen clearly; the arm and the shoulder do the work.
- **S09** — three limbs on the road, right arm reaching. Head lowered to the
  road; amber eyes reflect the red tail lights.
- **S10** — in the crater dust, light the chest from the front and the eyes
  from the tail lights behind camera (subtle, motivated).
- **S11/S12** — only the forelimb and one eye in the gap of the sealed portal.

## 8. Production plan

| Stage | Owner | Status |
|---|---|---|
| Design sheet v1.0 | A1 | Done (this file) |
| Blockout + scale check + design previews | A1 | Done (`build/characters/previews/colossus_studio_*.png`) |
| Sculpt/sculpt-refine of the skin mesh, split ridges, teeth, gums, lids | A2 build, A1 approval | After QG-A |
| Rig: 60+ bones (spine 8, head 6, arms 5×2, legs 4×2, tail 4, fringe 8) | A2 | After animatic |
| Actions: knuckle-run cycle, rise, sweep, slam, lunge, roar | A2 animation, A1 review | After rig |
| Fringe / moss secondary motion and breath vapour | A2 | With rig |

**Known limitations of the blockout (not defects, work for the sculpt pass):**
skin-modifier junction creases at the shoulders and hips; ridges are straight
cones; fingers/toes are not modelled; no eyelids or lips; the body reads as
smooth mass at close range — keep it in mid-ground, fog and shadow until the
sculpt pass.
