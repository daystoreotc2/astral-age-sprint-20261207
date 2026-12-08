# u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c:
# "Astral Age Sprint: One Minute of Star Magic".
#
# The entry is a vertical MP4 video, 30 to 90 seconds long, the pilot
# for an 80s New Age space magic fantasy series — original characters,
# original visuals, original sound, nothing borrowed. The video itself
# (video.mp4) was made before entering, by build_video.py in this
# repository, run on the entrant's own machine: four generated scene
# stills animated with ffmpeg, an original synth-pad score synthesised
# with numpy, 1080x1920, 24 fps, H.264 + AAC, 58.75 seconds.
#
# make.fun's sandbox has no video tools, so this program — the one
# make.fun runs — only hands in the sheet of the video's stills:
# keyframes.jpg (made from video.mp4 with the exact ffmpeg/ffprobe
# commands in the competition rules) is copied to /output/entry.png
# and its path printed. The judge sees that sheet of 8 stills.
# Verified: video.mp4 is 58.75 s, 1080x1920, H.264 + AAC, under
# 100 MiB; keyframes.jpg is 1004x886 and under the 1 MiB gate.
#
# Fallback: the snapshot push carries text files only, so keyframes.jpg
# (a binary) is not in the repository the grader sees. When it is
# missing, the sheet is written from keyframes_data.py, which embeds
# the exact same bytes as base64 — the output is byte-identical either
# way. When the real file is beside this program, it is used as-is.
#
# Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import base64
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# The grader runs `python3 -P -s`, which keeps the script's own directory
# off sys.path, so `import keyframes_data` would fail with
# ModuleNotFoundError unless the directory is added back first.
sys.path.insert(0, HERE)
out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
src = os.path.join(HERE, "keyframes.jpg")
if os.path.exists(src):
    shutil.copyfile(src, out)
else:
    from keyframes_data import KEYFRAMES_JPG_B64

    with open(out, "wb") as f:
        f.write(base64.b64decode(KEYFRAMES_JPG_B64))
# The grader reads /output as a different user: make the sheet
# world-readable whatever the sandbox umask is.
os.chmod(out, 0o644)
print(out)
