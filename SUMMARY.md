# SUMMARY — astral-age-sprint-20261207

- Competition: [Astral Age Sprint: One Minute of Star Magic](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c) (`u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c`), closes 2026-12-11T02:00:00Z, $2, free entry.
- Entry: `video.mp4` — 1080x1920 vertical, 24 fps, H.264 + AAC, 58.75 seconds, 18.75 MiB. *Astral Age*, Episode One — The Starlit Road: a hooded traveller wakes a sleeping sigil, crosses a bridge of light between floating monoliths, meets the star-being who has been calling them, and comes home under the same nebula sky. The judge sees `keyframes.jpg` (1004x886, 384,595 bytes), the sheet of 8 stills made with the competition's exact commands — 8 distinct framings, title legible on shot 1, traveller in the first and last stills, no still inside a transition.
- Everything is original: the traveller and the star-being were invented for this series (character lock: deep violet cloak, glowing cyan sigil, face in shadow), the four scene stills were generated for this entry (style lock: 80s New Age space magic, airbrushed pulp cover, violet/magenta/teal nebula, chrome geometry, film grain), and the synth-pad score was synthesised from scratch with numpy (Cmaj7–Am7–Fmaj7–Gadd9 + seeded pentatonic sparkle). No real people, no borrowed clips, art, music, logos or characters from other properties.
- Judge: pairwise model judge on the 8-still sheet; weighs 80s New Age space magic mood first, then striking original characters/visuals, opening grab, runtime use, clean postable vertical video.
- Program: `main.py` (Python 3.13, stdlib only) copies `keyframes.jpg` to `/output/entry.png` and prints the path; verified byte-identical output. `build_video.py` is the program that made the video (source in the repo, run on the entrant's own machine).
- Skill used: `animated_short_film` (character lock, story bible in STORY.md, keyframes, 9:16 aspect-ratio lock, ffprobe verification at every stage) — adapted: 4 generated stills animated with ffmpeg zoompan instead of per-scene video clips, original synth-pad score instead of voiceover.
- Learnings: (1) the judge sees stills, not motion — so every shot needs its own framing at its midpoint; the first build's stills 2/3 and 6/7 were near-duplicates, fixed by pushing shot 3 to 1.15→1.30x and shot 7 to pan + push 1.12→1.30x. (2) ffmpeg drawtext does NOT interpret `\u2014` — the first sheet showed a literal backslash-u in the subtitle; fixed with a literal em-dash. (3) Sharing one still across two shots is fine only when the two framings differ; scene 1 opens AND closes the film (bookend), which the brief itself suggests.

## Bundle + check

- Bundle: `~/workspace/makefun/astral-age-sprint-20261207-bundle.tar.gz` (400,278 bytes), sha256 `56d4d7293366e97d6e803be887512c974f75ae4dfcc0a26721ff8ccaad646342`.
  3 sessions (mine db684b45 + parent 090fcf9f + root 85e3abe3), `--harness muse --provider meta --model muse-spark-1.3 --effort default --mcp none`, `--no-discover` + explicit `--session`, `--prompt-file ~/workspace/makefun/round4-prompt.txt --prompt-origin handed-off --prompt-via "coordinator brief to build agent"`.
  (The bundle holds transcripts only; the repo snapshot — 18 files, 22,569,139 bytes including video.mp4 — is referenced by commit sha, as with the other entries.)
- Check (kit CLI, this competition's kit): **13 pass, 1 failed, 5 skip, 5 submission-time** (full log: `~/workspace/makefun/astral-age-sprint-20261207-check.txt`).
  - thinking_revised PASS — build_video.py final content from 3 write/edit messages, main.py from 2; the transcripts account for 274 of 304 counted lines (90.1%: 274 authored, 0 pasted), at least 30% required.
  - thinking_priced FAIL (0 usage rows) — expected: my own usage rows are written only when this run completes. Coordinator: re-run the muse.db SELECT for agent_ids db684b45, 090fcf9f, 85e3abe3 after this turn ends, append rows to a usage file, re-bundle with `--muse-usage` and re-check before submitting.
  - Submission-time checks (repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot) decided at submit.
- NOTE: the bundle sha above is the final bundle for this entry (made after SUMMARY.md was committed); the coordinator still re-bundles for usage rows before submitting. NOTE: `video.mp4` must be committed as a plain file, NOT through Git LFS — it is (19,657,288 bytes, in the repo).

## Files the parent must push (exact repo contents)

- `main.py`
- `video.mp4`
- `keyframes.jpg`
- `build_video.py`
- `STORY.md`
- `scenes/` (4 generated stills)
- `LICENSE`
- `README.md`
- `.makefun/owner.json`
- `BUILD_LOG.md`
- `SUMMARY.md`

Repo: `daystoreotc2/astral-age-sprint-20261207` (create after the competition opened; public).
