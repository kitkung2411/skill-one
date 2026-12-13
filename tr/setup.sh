#!/usr/bin/env bash
# Set up a work dir for rendering videos in a fresh session.
# Usage: bash tr/setup.sh [work_dir]   (default: /projects/sandbox/.work)
# The sandbox home dir is read-only, so everything lives in the work dir.
set -euo pipefail
WORK="${1:-/projects/sandbox/.work}"
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$WORK" "$WORK/pythainlp-data"
python3 -m venv "$WORK/v"
"$WORK/v/bin/pip" install -q -r "$HERE/requirements.txt"
ln -sf "$("$WORK/v/bin/python3" -c 'import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())')" "$WORK/ffmpeg"
"$WORK/ffmpeg" -version | head -1
"$WORK/v/bin/python3" -c "from PIL import features; assert features.check('raqm'), 'Pillow needs raqm for Thai text'; print('raqm OK')"
if [ -n "${ELEVENLABS_API_KEY:-}" ]; then echo "ELEVENLABS_API_KEY is set"; else echo "WARNING: ELEVENLABS_API_KEY is not set"; fi
echo "Ready. Export PYTHAINLP_DATA_DIR=$WORK/pythainlp-data before running tts_eleven.py"
