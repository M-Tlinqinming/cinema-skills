# Model Prompt Craft & Native Cinema Audio Reference

Consult during **Phase 2–3 (Image Keyframes)** and **Phase 4 (`prompts_video.md`)**.

## 1. Image Keyframe Prompts (Gemini / Nano Banana Pro)

Structure every keyframe prompt in **4 clean blocks**:
1. **Composition Lock** (when using 3D ref): Explicitly state which reference controls *camera angle & framing* (`ref_XX.png`) vs which reference controls *subject design & atmosphere* (`kf_01.png`).
2. **Physical Materiality**: Specify weathered real-world surfaces (scratched brushed titanium, reentry soot, riveted seams, translucent cryo-vapor, swirling volumetric gas with dark dust filaments) — concrete textures beat vague words like "hyperdetailed" or "8k".
3. **Motivated Lighting & Optics**: Key light source & color temperature, shadow density, shallow depth of field, subtle horizontal anamorphic flare, optical halation, fine `70mm` / `35mm` film grain.
4. **Clean Frame Guardrails**: Explicitly state `16:9 widescreen, zero text, zero watermarks, zero borders`.

## 2. Google Flow — Veo 3.1 (Frames to Video / Image to Video)

- **Settings**: `Veo 3.1 - Quality` (or `Fast` for quick motion tests), `16:9`, `Audio On`.
- **Start Frame only** vs **Start + End Frames**:
  - Use **Start Frame only** for organic continuous motion (drifting past a churning black hole, atmospheric tracking shots) so fluid/smoke physics stay natural.
  - Use **Start + End Frames** for dramatic trajectory transitions (e.g., tight plasma ignition burst pulling back into a wide cosmic escape vista).
- **Prompt Formula**:
  - `[Cinematography & Lens]` + `[Exact Camera Movement]` + `[Subject Action & Secondary Physics (vapor/sparks/debris/cloth)]` + `[Environment Motion & Light Shift]` + `[Film Finish, no sudden cuts]`.
  - **`Audio:` block (critical for Veo 3.1!)**: Explicitly direct sub-bass ambience, physical foley synced to motion, intentional silence beats, and orchestral/organ musical mood. Never leave audio unspecified.

### Audio Direction Vocabulary That Works Well in Veo 3.1
- **Tension / Scale**: `Deep colossal sub-bass gravitational hum`, `distant low brass and pipe organ drone swelling slowly`, `subtle pressurized metallic hull creaks`.
- **Contrast Beat**: `Half-second of absolute vacuum silence shattered by...`
- **Action Foley**: `Crisp short bursts of pressurized cryo-nitrogen gas hissing into vacuum`, `thunderous chest-rattling supersonic plasma ignition boom and sustained turbine roar`.

## 3. Seedance 2.5 / Kling / Video-Guided Routes

- **Seedance 2.5**: Supports multi-reference anchoring (character/vehicle sheet + environment + optional 3D layout video). Keep motion verbs sequential (`First ..., then ..., finally ...`) and specify exact camera speed (`slow steady dolly push-in`, never contradictory moves like `zoom in while pulling back`).
- **Companion Skill**: If `smixs/visual-skills` (`@image` / `@video`) is installed globally, consult it for model-specific syntax nuances on Kling 3.0 Omni, Seedance 2.5, and GPT Image 2.5.

## 4. Unified Score Tip (Solving Multi-Clip Music Cuts)

When stitching `3–5` separate 8-second Veo clips, native music tracks can shift key between shots:
- Keep Veo's `Audio:` focused mainly on **diegetic physical SFX + low sub-bass ambience** (or subtle drones), and optionally drop a single continuous `30 s` orchestral/organ music bed (e.g. Google Lyria 3) at `audio/score.wav` so `scripts/assemble_film.py` blends one uninterrupted cinema score across every cut!
