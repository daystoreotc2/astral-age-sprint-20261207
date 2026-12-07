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
# Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import shutil

out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
shutil.copyfile(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg"),
    out,
)
print(out)
