#!/bin/bash
# ./make.sh episodes/<name> [stills]   -> episodes/<name>/build/video.mp4
set -euo pipefail
.venv/bin/python audio.py "$1"; node render.js "$1" "${2:-video}"
if [ "${2:-video}" = stills ]; then ffmpeg -y -loglevel error -i "$1/build/s%02d.jpg" -vf scale=300:-1,tile=8x3 -frames:v 1 "$1/build/sheet.jpg"; else .venv/bin/python check.py "$1"; fi
