"""One-click 24fps Cinema Master Assembler (16:9 + 2.39:1 Theatrical Scope).

Stitches clips/shot_01.mp4 .. shot_NN.mp4 in sorted order with smooth crossfades,
optional unified music bed (audio/score.wav or .mp3), and EBU R128 loudness normalization.

Usage:
  python assemble_film.py --dir /path/to/project
  python assemble_film.py --dir . --fade 0.30 --fps 24 --score-vol 0.55
"""
import argparse
import pathlib
import subprocess
import sys


def probe_duration(path: pathlib.Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


def has_audio(path: pathlib.Path) -> bool:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=codec_type", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True,
    )
    return "audio" in r.stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=".", help="Project folder containing clips/shot_*.mp4")
    ap.add_argument("--fade", type=float, default=0.30, help="Crossfade seconds between shots")
    ap.add_argument("--fps", type=int, default=24, help="Output cinema frame rate (default 24)")
    ap.add_argument("--score-vol", type=float, default=0.55, help="Optional audio/score.* mix gain")
    a = ap.parse_args()

    root = pathlib.Path(a.dir).resolve()
    clips = sorted((root / "clips").glob("shot_*.mp4"))
    if not clips:
        print(f"No clips/shot_*.mp4 found in {root}")
        return 1

    durs = [probe_duration(c) for c in clips]
    print("Clips:", [(c.name, f"{d:.2f}s", "audio" if has_audio(c) else "silent") for c, d in zip(clips, durs)])

    score_file = next((root / "audio" / f"score{ext}" for ext in (".wav", ".mp3", ".m4a", ".flac") if (root / "audio" / f"score{ext}").is_file()), None)

    vf_parts, af_parts = [], []
    for i, c in enumerate(clips):
        vf_parts.append(
            f"[{i}:v]scale=1920:1080:force_original_aspect_ratio=increase,"
            f"crop=1920:1080,fps={a.fps},setsar=1,format=yuv420p[v{i}]"
        )
        if has_audio(c):
            af_parts.append(f"[{i}:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo[a{i}]")
        else:
            af_parts.append(f"anullsrc=r=48000:cl=stereo:d={durs[i]:.3f}[a{i}]")

    cur_v, cur_a = "v0", "a0"
    acc_dur = durs[0]
    fade = a.fade
    for i in range(1, len(clips)):
        off = max(0.2, acc_dur - fade)
        nxt_v, nxt_a = f"vx{i}", f"ax{i}"
        vf_parts.append(f"[{cur_v}][v{i}]xfade=transition=fade:duration={fade:.3f}:offset={off:.3f}[{nxt_v}]")
        af_parts.append(f"[{cur_a}][a{i}]acrossfade=d={fade:.3f}:c1=tri:c2=tri[{nxt_a}]")
        cur_v, cur_a = nxt_v, nxt_a
        acc_dur = off + durs[i]

    vf_parts.append(f"[{cur_v}]fade=t=in:st=0:d=0.45,fade=t=out:st={max(0.0, acc_dur - 0.8):.3f}:d=0.8[vout]")

    cmd = ["ffmpeg", "-y", "-loglevel", "warning"]
    for c in clips:
        cmd += ["-i", str(c)]
    if score_file is not None:
        idx = len(clips)
        cmd += ["-i", str(score_file)]
        af_parts.append(
            f"[{idx}:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,"
            f"atrim=0:{acc_dur:.3f},afade=t=in:st=0:d=0.6,afade=t=out:st={max(0.0, acc_dur - 1.2):.3f}:d=1.2,"
            f"volume={a.score_vol}[ascore]"
        )
        af_parts.append(f"[{cur_a}][ascore]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11[aout]")
    else:
        af_parts.append(f"[{cur_a}]afade=t=in:st=0:d=0.3,afade=t=out:st={max(0.0, acc_dur - 0.8):.3f}:d=0.8,loudnorm=I=-15:TP=-1.5:LRA=11[aout]")

    out_dir = root / "final"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_169 = out_dir / "master_16x9.mp4"
    out_scope = out_dir / "master_239scope.mp4"

    subprocess.run(
        cmd + [
            "-filter_complex", ";".join(vf_parts + af_parts),
            "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "slow",
            "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(out_169),
        ],
        check=True,
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "warning", "-i", str(out_169),
            "-vf", "crop=1920:804:0:138",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "slow",
            "-c:a", "copy", "-movflags", "+faststart", str(out_scope),
        ],
        check=True,
    )
    print(f"DONE:\n  16:9  -> {out_169}\n  2.39  -> {out_scope}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
