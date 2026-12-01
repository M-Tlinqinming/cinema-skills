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
- **CRITICAL I2V Motion-Only Law (Prevents Static Shimmering Wallpaper!)**:
  - **DO NOT re-describe static elements already visible in the First Frame** (color, armor shape, background stars, film grain).
  - **Ban lazy non-rendering adjectives**: `cinematic`, `majestic`, `monumental`, `epic`, `stunning`, `masterpiece`, `high quality`.
  - Lead with `Maintain the exact <subject> and <environment> from the first frame.` + `[Lens + one motivated camera move]`.
  - **Structure EVERY 8-second clip into explicit timecoded beats (`0–3s` → `3–6s` → `6–8s`)** with concrete physical cause-and-effect (`flare hits wing → two red-hot tiles shear off with sparks → nose dips 5° → rear vents flicker dead`) ending on a clear **final frame destination**.
  - **Use Veo 3.1's unique Audio / Dialogue / SFX labels explicitly**:
    - `Audio:` ambient space/room tension + music swell or deliberate vacuum silence (`total vacuum silence from 4.0 to 7.8 seconds`)
    - `Says:` native synced voice or crackling radio line (`Over crackling cockpit radio, a pilot shouts, "..."`, max 8 seconds of speech!)
    - `SFX:` time-pinned physical hits (`(heavy metallic throttle clack at 7.2 seconds)`)
- **Veo 3.1 Structured JSON Timeline Fallback**: When prose prompts still drift on timing or bleed mood colors onto objects, provide a structured JSON prompt (`version: "veo-3.1"`, `continuity`, `scenes: [{start, end, camera, action, audio/sfx/says}, ...]`).
- **Start Frame only** vs **Start + End Frames**:
  - Use **Start Frame only** when fluid physics or crisis progression needs organic latitude.
  - Use **Start + End Frames** for dramatic trajectory payoffs (e.g., tight plasma ignition burst pulling back into a wide escape panorama).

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
