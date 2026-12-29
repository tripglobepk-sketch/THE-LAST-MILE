# THE LAST MILE — PRODUCTION CREDITS

| Field | Value |
|---|---|
| Owner | Agent 1 — Creative Director |
| Version | 1.0 (draft, 2026-12-29) — **not for release yet** |
| Rule | Every third-party asset used in the film gets a line here **before** the first downloaded file enters the project. Format: asset ID · work title · author · source URL · licence · changes made |

This file is the credit block the film must ship with. It grows as assets enter
production. The final end credits are built from section 1 and 2 at M8.

---

## 1. Third-party works (must be credited on screen or in the end credits)

### 1.1 Vehicle model — `VEH_GWAGON_01` (hero car)

- **Work:** "Gelandewagen G-Class" (v57 assembled model), Thingiverse thing 4807995
- **Author:** Anatoliy Larsen (Thingiverse user **Vorobej72**)
- **Source:** https://www.thingiverse.com/thing:4807995
  · download used: https://archive.org/download/thingiverse-4807995/_4807995.zip
  (archive.org item `thingiverse-4807995`), file `files/Gelandewagen_G-Class_v57.stl`,
  sha256 `bcc4c3469cd754134ada0ec85296c907dd9dc17d118eab595120ddef9a6b9f0e`
- **Licence:** archive.org item record states **CC-BY 4.0**
  (https://creativecommons.org/licenses/by/4.0/). The author's own `LICENSE.txt`
  in the zip states **"cc-sa"**. Conflict recorded — D-029. **Owner confirmed the
  use on 2026-12-29; the production treats the model under the stricter author
  licence CC BY-SA 4.0 (D-038).**
- **Changes:** rotated 180° and scaled to 4.87 m length; faces reassigned to
  project materials (gloss black paint, dark glass, rubber, rim, headlight LED,
  tail light); wheels split off for rotation; two small emissive headlight lens
  discs added in front of the lamp bowls.
- **Credit line (final):**
  `G-Class vehicle model "Gelandewagen G-Class" by Anatoliy Larsen (Vorobej72), Thingiverse thing:4807995, CC BY-SA 4.0 — modified (scale, materials, wheels, lights).`

### 1.2 Road surface texture — `TEX_ASPHALT_02`

- **Work:** "Asphalt 02" (2K JPG PBR set: diffuse, normal GL, roughness, AO, displacement)
- **Author:** Poly Haven (polyhaven.com)
- **Source:** https://polyhaven.com/a/asphalt_02
- **Licence:** CC0 1.0 (public domain dedication) — no credit required; given as courtesy
- **Changes:** loaded in the wet-asphalt shader with a procedural puddle mask
  (`blender/environment/corridor_kit/corridor_base.py`).

### 1.3 Environment models — `ENV_TREE_FIR_01` (forest, conifers)

- **Work:** "Fir Tree 01" (`fir_tree_01`, 1K .blend: 3 tree variants a/b/c with LOD0–LOD2, bark/trunk/twig/dead-branch materials and texture PNGs)
- **Author:** Poly Haven (polyhaven.com)
- **Source:** https://polyhaven.com/a/fir_tree_01 · files via the Poly Haven files API (`blend/1k`), stored in `assets/environment/ENV_TREE_FIR_01/` (git-ignored)
- **Licence:** CC0 1.0 (public domain dedication) — no credit required; given as courtesy
- **Changes:** LOD1 and LOD2 meshes are instanced and scaled 0.8–1.7× as the corridor forest (`blender/environment/corridor_kit/corridor_trees.py`).
- **Credit line (courtesy):** `Fir tree models "Fir Tree 01" by Poly Haven (polyhaven.com), CC0 — instanced and scaled.`
- **Also downloaded on the Agent 1 VM (not yet used in a render, CC0):** `fir_sapling` (`ENV_TREE_FIR_SAPLING_01`), `pine_sapling_small` (`ENV_TREE_PINE_SAPLING_SMALL_01`).

### 1.4 Tools (credit as courtesy, not a licence requirement)

- **Blender 4.2 LTS** (© Blender Foundation, GPL) — 3D production
- **Cycles** — render engine
- **FFmpeg** — assembly and encoding (planned)

---

## 2. Original work (project-owned, no third-party credit needed)

- Story, screenplay beats, storyboard, shot list: Agent 1 (Creative Director), 2026-12-29
- `VEH_GWAGON_BLOCKOUT_01` — scripted G-Class blockout (`blender/vehicle/gwagon/gwagon_blockout.py`)
- `CHAR_COLOSSUS_01` — design, blockout, hide/bark/moss materials (`blender/characters/colossus/colossus_blockout.py`)
- Corridor look-dev kit — procedural conifers (fallback), real-fir forest instancer (`corridor_trees.py`), rain, fog, wet asphalt shader, real-camera finish chain, reflector post (`blender/environment/corridor_kit/`)
- S02 look-dev scene (`blender/shots/S02_THE_BLACK_WAGON/lookdev_s02.py`)

---

## 3. Pending items (to fill before release)

| Asset | What is needed |
|---|---|
| `CHAR_WANDERER_01` | Grab3D zombie GLB credit (author, URL, licence) — D-030 |
| `ENV_TREE_FIR_01` and saplings | Poly Haven CC0 — credit given as courtesy in §1.3 |
| `CHAR_COLOSSUS_01` | Original — no credit |
| Environment models (firs, rocks, signs) | Poly Haven CC0 credits if used |
| HDRIs / skies | Poly Haven CC0 credits if used |
| Audio (SFX, ambience, music) | OpenGameArt CC0 pack credits — D-026 |
| Fonts for the title | Licence and credit — still open; no font has been chosen or used yet |

*End of credits draft.*
