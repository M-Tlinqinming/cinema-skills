---
name: cinema-storyboard
description: >-
  Direct and build story-driven cinema AIGC storyboards, second-by-second timelines, consistent keyframes, 5-minute
  Blender 3D previs camera layouts, and Google Flow (Veo 3.1) / Seedance / Kling prompt packs. Activate when the user
  asks to design a film storyboard, plan shots/camera moves, turn a concept or 3D layout into photorealistic movie
  keyframes, maintain multi-angle visual consistency, write timecoded Veo/Seedance video prompts, assemble generated
  clips into a 24fps cinema cut, or log a post-mortem lesson to evolve this directing workflow.
---

# Cinema Storyboard & 3D-Guided AIGC Director (v1.1)

Turn a film concept into a story-driven, second-by-second storyboard, visually consistent keyframes, motion-only video prompts, and a 24fps master cut.

> Read [`references/director-changelog.md`](./references/director-changelog.md) at kickoff so past production rules govern every shot. If the companion `video` skill (`smixs/visual-skills`) is installed, also follow its dramaturgy & model syntax rules.

## Phase 1: Story Spine, Five Anchors & Timecoded Shotlist (NO Wallpaper!)

> **Anti-Wallpaper Law**: A pretty shot without human desire, obstacle, a Crack beat, and causal action-reaction across cuts is screensaver wallpaper, not cinema.

1. Lock three inputs briefly: **theme/emotion**, **target duration** (default `24–32 s`), and **video model** (default `Google Flow Veo 3.1`, `16:9` native with `2.39:1` scope-safe framing).
2. Commit to **Five Anchors** in `shotlist.md` before designing any frame (see [`references/cinema-grammar.md`](./references/cinema-grammar.md)):
   - **Main Emotion**, **Visual Motif** (recurs in every clip), **Anchor Object**, **The Crack** (crisis/turning point), and **Final Image**.
   - **Mix Exterior Scale with Human/Interior Stakes**: never write 3–4 detached exterior vehicle beauty shots in a row — include at least one intimate human/cockpit/hand/reaction clip carrying the decision!
3. Build a **Master Timeline Table (`0:00 → END`)** across `3–5` long breathing shots (`6–8 s` each), where **every clip is broken into 2–3 internal timecoded beats** (`0–3s / 3–6s / 6–8s`), **every clip passes the Three-Detail Audit** (1 environmental pressure + 1 physical micro-action + 1 sound/visual motif), and **the final 0.5s of Clip N physically triggers the opening of Clip N+1** (action-reaction or J-cut).
4. Choose **Composition Mode** per shot:
   - **Pure-AI Mode**: direct concept/interior/character keyframes without 3D overhead.
   - **5-Minute Blender 3D Previs Mode** (for strict multi-angle exterior consistency, complex 3D camera trajectories, or multi-subject occlusion): consult [`references/blender-3d-layout.md`](./references/blender-3d-layout.md). Export fast proxy framing stills (`refs_3d/`) or a layout video (`layout_video.mp4`). Never spend hours hand-modeling hero detail or Cycles shaders.

**Completion criterion**: `shotlist.md` contains the Five Anchors, Master Timeline Table with second-by-second beats, causal cut triggers, and passes the Three-Detail Audit on every shot.

## Phase 2: Hero Styleframe Hard Gate (1 Image First)

1. Generate **Clip 1 Hero Styleframe** (`keyframes/kf_01_*.png`) using the image generator (`refs_3d/ref_01_*.png` as strict framing lock if 3D mode).
2. Visually inspect for zero plastic CG look, zero text/watermarks, and genuine film-still materiality.
3. **Human Gate**: Present Clip 1 to the user. Iterate until approved — **never generate remaining keyframes or spend video credits before Clip 1 passes**.

**Completion criterion**: User approves `keyframes/kf_01_*.png` as the visual bible anchor.

## Phase 3: Anchor-Locked Multi-Shot Keyframes

1. Generate remaining keyframes (including interior human/decision frames and end frames where start+end interpolation is planned) using **dual-reference anchoring**:
   - **Anchor A (Visual Continuity)**: approved `keyframes/kf_01_*.png` (locks lighting palette, optical look, weathering, and vehicle/world identity).
   - **Anchor B (Camera & Blocking)**: that shot's `refs_3d/ref_XX.png` (or explicit framing brief for interior/character clips).
2. Visually inspect every generated frame for drift; regenerate any drifted frame individually.
3. Run [`scripts/make_storyboard_sheet.py`](./scripts/make_storyboard_sheet.py) to compile `keyframes/storyboard.jpg` (and `compare_3d_vs_aigc.jpg` if `refs_3d/` exists) for user approval.

**Completion criterion**: All keyframes visually verified, consistent with Clip 1, and compiled into `keyframes/storyboard.jpg`.

## Phase 4: Motion-Only Timecoded Video Pack & 24fps Cinema Assembly

1. Write `prompts_video.md` using [`references/model-prompts.md`](./references/model-prompts.md):
   - **I2V Motion-Only Law**: When using a First Frame in Veo 3.1 / Seedance / Kling, **never waste tokens re-describing static visuals already in the frame** and **ban empty filler words** (`cinematic`, `majestic`, `monumental`, `stunning`, `masterpiece`).
   - Describe **ONLY**: `Maintain the exact ... from the first frame`, lens & motivated camera move, explicit `0–3s / 3–6s / 6–8s` physical cause-and-effect events, light changes, mandatory final-frame destination, and explicit `Audio:` / `SFX:` / `Says:` (dialogue/radio!) cues.
   - For Veo 3.1, provide **both** a crisp 60–110 word Motion-Only Prose prompt **and** a structured timecoded JSON fallback.
2. Once clips land in `clips/shot_01.mp4 .. shot_NN.mp4` (plus optional unified score in `audio/score.wav`/`.mp3`), run [`scripts/assemble_film.py`](./scripts/assemble_film.py) to output `final/master_16x9.mp4` and `final/master_239scope.mp4` (`24fps`, H.264 CRF 16, `-15 LUFS`).

**Completion criterion**: Master cut plays cleanly with verified `ffprobe` streams, causal story flow, and balanced audio.

## Phase 5: Post-Mortem Evolution Loop

Whenever the user critiques a generated clip or finished cut:
1. Diagnose the root cause honestly (story/timeline vs prompt syntax vs visual anchor vs 3D layout).
2. Append a concrete, checkable rule to [`references/director-changelog.md`](./references/director-changelog.md).
3. Commit and push to `M-Tlinqinming/cinema-skills` and run `npx skills add M-Tlinqinming/cinema-skills -g -y` so every machine inherits the upgrade.
