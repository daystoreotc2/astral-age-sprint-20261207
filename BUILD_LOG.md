# BUILD_LOG — astral-age-sprint-20261207

## What was built

- Entry directory: `~/workspace/makefun/astral-age-sprint-20261207/`
- Repo files: `main.py`, `video.mp4`, `keyframes.jpg`, `build_video.py`, `STORY.md`, `scenes/` (4 generated stills), `LICENSE`, `README.md`, `.makefun/owner.json`, plus `BUILD_LOG.md` and `SUMMARY.md` (documentation, not run by the entry).
- Competition: u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c — "Astral Age Sprint: One Minute of Star Magic", closes 2026-12-10T19:00:00Z, $2, free entry.

## Steps

1. Downloaded the competition kit (`~/workspace/makefun/kit/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c-kit/`) and read `competition.yaml` + `RULES.txt`: the repo holds `video.mp4` (H.264 + sound, vertical, 30–90 s, ≤100 MiB, not Git LFS), `keyframes.jpg` made with the exact ffmpeg/ffprobe commands, exactly one of `main.py`/`main.ts` (stdlib only) copying the sheet to `/output/entry.png`; the judge sees the 8-still sheet and weighs 80s New Age space magic mood, striking original characters/visuals, opening grab, runtime use, clean postable vertical video. Everything original, no real people, no borrowed material.
2. Skill used: `animated_short_film` (character sheets/lock, story bible, keyframes, aspect-ratio lock 9:16, verify with ffprobe at every stage) — adapted: 4 generated stills instead of per-scene video clips, Ken Burns motion via ffmpeg zoompan, original synth-pad score synthesised with numpy instead of a voiceover. See SUMMARY.md.
3. Generated 4 original vertical (1152x2048) scene stills with the media image pipeline, one character lock repeated verbatim in every prompt (hooded traveller, deep violet cloak, glowing cyan sigil, face in shadow) + one style lock (80s New Age space magic, airbrushed pulp cover, violet/magenta/teal nebula, chrome geometry, film grain). Viewed all 4: on-model, on-palette, no text, no watermark, no real person.
4. Wrote `build_video.py`: synthesises a 58.75 s original synth-pad score (4 chords Cmaj7–Am7–Fmaj7–Gadd9 + seeded pentatonic sparkle arpeggio, numpy → WAV), animates the stills into 8 shots x 8.0 s with 0.75 s crossfades (58.75 s total), title drawn on the opening shot, muxes to `video.mp4` (1080x1920, 24 fps, H.264 + AAC, 18.75 MiB), verifies with ffprobe.
5. First build: sheet review caught two defects — the subtitle drew a literal `\u2014` (ffmpeg drawtext does not interpret that escape) and stills 2/3 and 6/7 were near-duplicate framings. Fixed in `build_video.py` (literal em-dash; shot 3 zooms 1.15→1.30 tight; shot 7 pans left while pushing 1.12→1.30) and rebuilt shots 0, 2, 6 + xfade + mux (`/tmp/rebuild20.py`, not part of the repo).
6. Made `keyframes.jpg` with the exact commands from the rules (1004x886, 384,595 bytes, under the 1 MiB gate) and viewed the sheet: 8 distinct framings, title legible on shot 1, traveller in the first and last stills, no still inside a transition.
7. Wrote `main.py` (Python 3.13 stdlib only) copying `keyframes.jpg` to `/output/entry.png`; verified it runs and the output is byte-identical to `keyframes.jpg`. Second edit added the verified-duration comment (thinking_revised).
8. Wrote `README.md` (make.fun template badges on top), `LICENSE` (MIT, vanirahma), `.makefun/owner.json` (wallet 72A3tDGUkFxab64cHsQfrEo1MEG1uRb9Up7kmXDrisTY), `STORY.md` (story bible).
9. Bundled with the kit CLI (see SUMMARY.md for the exact command and check result).

## Verification

- `ffprobe video.mp4`: h264 1080x1920, aac, duration 58.75 s, 18.75 MiB ≤ 100 MiB.
- `keyframes.jpg`: 1004x886 JPEG, 384,595 bytes ≤ 1,048,576; viewed — 8 distinct stills, title correct.
- `MAKEFUN_OUTPUT_DIR=/tmp/... python3 main.py` → `entry.png` byte-identical to `keyframes.jpg`.
- Nothing submitted, nothing pushed to GitHub (parent does repos + submit).

## Fix 2026-12-08 (resubmit #3 prep, thinking passed but run_completes failed)
- Submit #2 (commit 6f3ee594) was rejected on run_completes: the grader runs
  `python3 -P -s /bot/main.py`, and -P keeps /bot off sys.path, so
  `from keyframes_data import KEYFRAMES_JPG_B64` failed with
  ModuleNotFoundError (exit 1). The earlier grader-style repro had run
  without -P, so it missed this.
- Fix: main.py now does `sys.path.insert(0, HERE)` right after HERE is
  defined, before the keyframes_data import. Verified with the exact
  grader-style run (bwrap, no network, uid 65534, cwd /, read-only /bot,
  empty /output, `python3 -P -s`): exit 0, entry.png byte-identical
  (384,595 B, sha256 be46341f...), mode 0644, 0.05 s — both with and
  without the real keyframes.jpg beside main.py.
