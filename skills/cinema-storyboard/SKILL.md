---
name: cinema-storyboard
description: >-
  Direct and build cinema-grade AIGC storyboards, consistent keyframes, 5-minute Blender 3D previs camera layouts,
  and Google Flow (Veo 3.1) / Seedance / Kling prompt packs. Activate when the user asks to design a film storyboard,
  plan shots/camera moves, turn a concept or 3D layout into photorealistic movie keyframes, maintain multi-angle
  visual consistency, assemble generated video clips into a 24fps cinema cut, or log a post-mortem lesson to evolve
  this directing workflow.
---

# Cinema Storyboard & 3D-Guided AIGC Director

Turn a film concept into approved, visually consistent cinema keyframes, video-model execution prompts, and a 24fps master cut.

> Read [`references/director-changelog.md`](./references/director-changelog.md) at project kickoff so past production rules govern every shot.

## Phase 1: Brief, Pacing & Mode Routing

1. Lock three inputs with the user (keep it brief): **theme/emotion**, **target duration** (default `20–30 s`), and **target video backend** (default `Google Flow Veo 3.1`, `16:9` native with `2.39:1` scope-safe framing).
2. Break the story into a **breathing shotlist** — consult [`references/cinema-grammar.md`](./references/cinema-grammar.md):
   - `15–30 s` short film → **`3–5` long breathing shots** (`5–9 s` each). Avoid rapid 2-second PPT-style cutting.
   - Define for each shot: framing scale, lens focal length, camera motion, lighting motivation, and sound arc.
3. Choose the **Composition Mode** per project (or per shot):
   - **Pure-AI Mode (default for simple/expressive compositions)**: skip 3D entirely; generate visual anchor & storyboard compositions directly with the image model.
   - **3D Previs Layout Mode (use for strict multi-angle consistency, complex 3D camera moves, or multi-subject occlusion)**: consult [`references/blender-3d-layout.md`](./references/blender-3d-layout.md). Spend at most **5–10 minutes** blocking rough proxy primitives + camera keyframes in Blender to export framing stills (`refs_3d/`) or a layout video (`layout_video.mp4`) for video-guided models. Never spend hours hand-modeling hero details or Cycles shaders when AI is the final renderer.

**Completion criterion**: Written shotlist saved to `shotlist.md` and `refs_3d/` populated (if 3D Previs Mode is selected).

## Phase 2: Hero Styleframe Hard Gate (1 Image Before Everything Else)

1. Generate **Shot 1 Hero Styleframe** (`keyframes/kf_01_*.png`) using the image generator:
   - If 3D Previs Mode: pass `refs_3d/ref_01_*.png` as the strict composition/camera guide, instructing the image model to fully replace rough proxy geometry with photorealistic industrial/live-action detail, volumetric atmosphere, and film optics.
   - If Pure-AI Mode: generate a clean `16:9` hero concept still locking protagonist/vehicle design, color palette, lens character, and lighting motivation.
2. Inspect the generated image visually before proceeding. Verify zero plastic CGI look, zero text/watermarks, and genuine film-still quality.
3. **Human Gate**: Present Shot 1 to the user. Iterate on Shot 1 alone until the user approves the look — **never generate remaining keyframes or spend video credits before Shot 1 passes**.

**Completion criterion**: User approves `keyframes/kf_01_*.png` as the visual bible anchor.

## Phase 3: Anchor-Locked Multi-Shot Keyframes

1. Generate every remaining keyframe (start frames, plus end frames where start+end interpolation is needed) using **dual-reference anchoring**:
   - **Anchor A (Visual Continuity)**: approved `keyframes/kf_01_*.png` (locks subject geometry, materials, weathering, atmosphere, and lens look).
   - **Anchor B (Camera & Blocking)**: that shot's `refs_3d/ref_XX.png` (or approved rough composition sketch).
2. Visually inspect every generated frame for subject drift (extra wings/engines, mirrored details, broken lighting direction). Regenerate any drifted frame individually.
3. Run [`scripts/make_storyboard_sheet.py`](./scripts/make_storyboard_sheet.py) to build `keyframes/storyboard.jpg` (and `keyframes/compare_3d_vs_aigc.jpg` when `refs_3d/` exists) and present to the user.

**Completion criterion**: All keyframes approved, visually consistent with Shot 1, and compiled into `keyframes/storyboard.jpg`.

## Phase 4: Video Execution Pack & 24fps Cinema Assembly

1. Write `prompts_video.md` using [`references/model-prompts.md`](./references/model-prompts.md) (and companion `smixs/visual-skills` when installed):
   - Provide copy-paste English prompts per shot with explicit camera trajectory, subject physics, atmospheric motion, and **native cinema audio direction** (for Veo 3.1 / Seedance audio-enabled routes).
   - Map exact start/end keyframe files (or 3D layout video for video-guided models) and expected save paths (`clips/shot_01.mp4 .. shot_NN.mp4`).
2. Once clips land in `clips/` (and optional unified music bed in `audio/score.wav` or `.mp3`), run [`scripts/assemble_film.py`](./scripts/assemble_film.py) to produce:
   - `final/master_16x9.mp4` (`1920x1080`, `24fps`, H.264 CRF 16, EBU R128 `-15 LUFS`)
   - `final/master_239scope.mp4` (`1920x804`, `2.39:1` theatrical scope)

**Completion criterion**: Final master plays cleanly with verified `ffprobe` streams, balanced audio, and zero abrupt cut artifacts.

## Phase 5: Post-Mortem Evolution Loop

Whenever the user critiques a finished film or discovers a better prompting/3D technique:
1. Distill the root cause into one concrete, checkable rule.
2. Append it under a dated heading in [`references/director-changelog.md`](./references/director-changelog.md).
3. Offer to commit and push the update to `M-Tlinqinming/cinema-skills` so future projects never repeat the mistake.
