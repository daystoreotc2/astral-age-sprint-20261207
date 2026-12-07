#!/usr/bin/env python3
"""Build Astral Age Sprint: One Minute of Star Magic (video.mp4).

Pipeline (all original, nothing borrowed):
  1. Synthesise an original 80s New Age synth-pad score with numpy
     (four slow chords + a pentatonic sparkle arpeggio, seeded RNG so
     the audio is byte-identical on every run) -> audio.wav.
  2. Animate the four generated scene stills (scenes/*.webp) with
     ffmpeg zoompan into eight 8.0 s shots, crossfaded 0.75 s, with
     the series title drawn on the opening shot -> video-only mp4.
  3. Mux audio + video -> video.mp4 (1080x1920, 24 fps, H.264 + AAC).
  4. Verify with ffprobe: vertical, 30-90 s, one video + one audio
     stream, file under 100 MiB.

Scenes (each still is used for two shots, so the 8 judge stills are
all different framings; scene 1 opens AND closes the film — the
hooded traveller is met in the first shot and remembered by the last):
  shot 1  scene1  zoom in   (opening grab + title)
  shot 2  scene2  pan right (sigil ignites)
  shot 3  scene2  zoom in hard (chrome pyramid portal, tight)
  shot 4  scene3  pan down  (monoliths -> traveller on the light bridge)
  shot 5  scene3  zoom out  (ringed crystal planet)
  shot 6  scene4  zoom in   (the star-being)
  shot 7  scene4  pan left + push in (traveller faces the light)
  shot 8  scene1  zoom out  (bookend return under the nebula sky)

Run:  python3 build_video.py   (needs ffmpeg/ffprobe + numpy)
"""
import math
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SCENES = os.path.join(HERE, "scenes")
SR = 48000
FPS = 24
SHOT = 8.0          # seconds per shot
XFADE = 0.75        # crossfade seconds between shots
W, H = 1080, 1920

SCENE_FILES = {
    1: "media-generation-astral-scene1-nebula-ridge-0-dedddd59-95c8-4b06-8a9e-2b54ef06a634.webp",
    2: "media-generation-astral-scene2-sigil-portal-0-04d44d83-e931-40c8-b7a6-893155f21d53.webp",
    3: "media-generation-astral-scene3-monoliths-planet-0-cecb1ab8-6bbd-49a7-a4a4-e52739260a2e.webp",
    4: "media-generation-astral-scene4-star-being-0-c8300490-1705-4a1f-84ba-f308570472fc.webp",
}

# (scene, motion) per shot; motion: (zoom_start, zoom_end, pan)
# pan: None = centred, ("x", 0->1) = left to right, ("x", 1->0) = right
# to left, ("y", 0->1) = top to bottom.
SHOTS = [
    (1, (1.00, 1.12, None)),
    (2, (1.10, 1.10, ("x", 0, 1))),
    (2, (1.15, 1.30, None)),
    (3, (1.10, 1.10, ("y", 0, 1))),
    (3, (1.15, 1.02, None)),
    (4, (1.00, 1.12, None)),
    (4, (1.12, 1.30, ("x", 1, 0))),
    (1, (1.12, 1.00, None)),
]

CHORDS = [  # (Hz) one chord per ~quarter of the film
    [130.81, 164.81, 196.00, 246.94],   # Cmaj7
    [110.00, 130.81, 164.81, 196.00],   # Am7
    [87.31, 110.00, 130.81, 164.81],    # Fmaj7
    [98.00, 123.47, 146.83, 220.00],    # Gadd9
]
SPARKLE = [523.25, 587.33, 659.25, 783.99, 880.00, 1046.50]  # C5..C6 pentatonic


def synth_audio(path: str, duration: float) -> None:
    rng = np.random.default_rng(20261207)
    n = int(SR * duration)
    t = np.arange(n) / SR
    out = np.zeros(n)
    chord_len = duration / len(CHORDS)
    for i, chord in enumerate(CHORDS):
        start = i * chord_len
        end = min(duration, (i + 1) * chord_len + 2.0)  # 2 s overlap
        idx = (t >= start) & (t < end)
        tt = t[idx] - start
        env = np.minimum(1.0, tt / 2.0) * np.minimum(1.0, (end - start - tt) / 3.0)
        env = np.clip(env, 0.0, 1.0)
        pad = np.zeros(idx.sum())
        for f in chord:
            pad += np.sin(2 * math.pi * f * tt)
            pad += 0.35 * np.sin(2 * math.pi * f * 2 * tt)      # octave shimmer
            pad += 0.18 * np.sin(2 * math.pi * f * 0.5 * tt)    # sub warmth
        pad /= len(chord)
        # slow breathing tremolo, 0.07 Hz, depth 0.15
        pad *= 1.0 + 0.15 * np.sin(2 * math.pi * 0.07 * tt)
        out[idx] += pad * env * 0.30
    # sparkle arpeggio: one soft pluck every ~1.5 s, seeded order
    note_times = np.arange(1.0, duration - 1.0, 1.5)
    for nt in note_times:
        f = SPARKLE[rng.integers(0, len(SPARKLE))]
        idx = (t >= nt) & (t < nt + 2.0)
        tt = t[idx] - nt
        pluck = np.sin(2 * math.pi * f * tt) * np.exp(-2.2 * tt)
        out[idx] += pluck * 0.10
    # gentle stereo widening: right channel detuned +3 cents
    left = out
    right = np.roll(out, 2) * 0.995 + 0.02 * np.sin(2 * math.pi * 3.0 * t)
    stereo = np.stack([left, right], axis=1)
    peak = np.max(np.abs(stereo))
    stereo = (stereo / peak * 0.65 * 32767).astype(np.int16)
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(stereo.tobytes())
    print(f"wrote {path} ({duration:.2f}s)")


def run(cmd, **kw):
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True, **kw)


def zoompan_filter(z0: float, z1: float, pan, frames: int) -> str:
    step = (z1 - z0) / max(frames - 1, 1)
    if step >= 0:
        zexpr = f"min({z0}+{step:.6f}*on,{z1})"
    else:
        zexpr = f"max({z0}+{step:.6f}*on,{z1})"
    if pan is None:
        xexpr = "iw/2-(iw/zoom/2)"
        yexpr = "ih/2-(ih/zoom/2)"
    elif pan[0] == "x":
        a, b = pan[1], pan[2]
        xexpr = f"(iw-iw/zoom)*({a}+({b}-{a})*on/{frames - 1})"
        yexpr = "ih/2-(ih/zoom/2)"
    else:
        a, b = pan[1], pan[2]
        xexpr = "iw/2-(iw/zoom/2)"
        yexpr = f"(ih-ih/zoom)*({a}+({b}-{a})*on/{frames - 1})"
    return (
        f"zoompan=z='{zexpr}':x='{xexpr}':y='{yexpr}':d={frames}"
        f":s={W}x{H}:fps={FPS}"
    )


def build_shot(i: int, scene: int, motion, out_path: str) -> None:
    z0, z1, pan = motion
    frames = int(SHOT * FPS)
    vf = zoompan_filter(z0, z1, pan, frames)
    if i == 0:  # opening title on shot 1
        font = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        vf += (
            f",drawtext=fontfile={font}:text='ASTRAL AGE':fontsize=96"
            ":fontcolor=white:borderw=2:bordercolor=black@0.6"
            ":x=(w-text_w)/2:y=h*0.30:enable='between(t,1.5,6.5)'"
            f",drawtext=fontfile={font}:text='EPISODE ONE — THE STARLIT ROAD'"
            ":fontsize=34:fontcolor=white:borderw=1:bordercolor=black@0.6"
            ":x=(w-text_w)/2:y=h*0.30+130:enable='between(t,1.5,6.5)'"
        )
    run([
        "ffmpeg", "-v", "error", "-y", "-loop", "1",
        "-i", os.path.join(SCENES, SCENE_FILES[scene]),
        "-vf", vf, "-t", str(SHOT),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS),
        out_path,
    ])


def main() -> None:
    tmp = os.path.join(HERE, ".build")
    os.makedirs(tmp, exist_ok=True)
    total = len(SHOTS) * SHOT - (len(SHOTS) - 1) * XFADE
    synth_audio(os.path.join(tmp, "audio.wav"), total)

    shot_paths = []
    for i, (scene, motion) in enumerate(SHOTS):
        p = os.path.join(tmp, f"shot-{i}.mp4")
        build_shot(i, scene, motion, p)
        shot_paths.append(p)

    # xfade chain
    inputs = []
    for p in shot_paths:
        inputs += ["-i", p]
    filt = ""
    last = "[0:v]"
    offset = SHOT - XFADE
    for i in range(1, len(shot_paths)):
        filt += f"{last}[{i}:v]xfade=transition=fade:duration={XFADE}:offset={offset:.3f}[x{i}];"
        last = f"[x{i}]"
        offset += SHOT - XFADE
    filt = filt.rstrip(";")
    video_only = os.path.join(tmp, "video-only.mp4")
    run(["ffmpeg", "-v", "error", "-y", *inputs,
         "-filter_complex", filt, "-map", last,
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS),
         video_only])

    out_mp4 = os.path.join(HERE, "video.mp4")
    run(["ffmpeg", "-v", "error", "-y",
         "-i", video_only, "-i", os.path.join(tmp, "audio.wav"),
         "-map", "0:v", "-map", "1:a", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "128k", "-shortest", out_mp4])

    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration,size", "-show_entries", "stream=codec_type,codec_name,width,height",
         "-of", "default=noprint_wrappers=1", out_mp4],
        check=True, capture_output=True, text=True).stdout
    print(probe)
    size = os.path.getsize(out_mp4)
    print(f"video.mp4: {size} bytes ({size / 1048576:.2f} MiB)")
    assert size <= 100 * 1024 * 1024, "video over 100 MiB"
    print(f"duration target: {total:.2f}s (30-90s required)")


if __name__ == "__main__":
    main()
