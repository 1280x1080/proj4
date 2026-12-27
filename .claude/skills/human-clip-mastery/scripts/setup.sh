#!/usr/bin/env bash
# Installs what the clip editor needs. Safe to run again: it only does what is missing.
#   bash scripts/setup.sh            English, plus a second listener (Whisper) for shouting, Tagalog and every other language
#   bash scripts/setup.sh eu         the same + exact word times for European languages
#   bash scripts/setup.sh light      English only, 1 GB less
#
# Claude Code cloud: every new session starts on an empty machine. Paste this whole file into the environment's
# "Setup script" box (claude.ai/code, environment settings). It takes about 3 minutes once, then later sessions start ready.
set -u
WANT="${1:-en}"
if [ -n "${CLIP_MODELS:-}" ]; then M="$CLIP_MODELS"
elif [ -d "$HOME/.cache/clip-editor/models" ]; then M="$HOME/.cache/clip-editor/models"
elif [ -w /opt ]; then M=/opt/clip-editor/models
else M="$HOME/.cache/clip-editor/models"; fi
mkdir -p "$M"
R=https://github.com/k2-fsa/sherpa-onnx/releases/download
BAD="$(mktemp -d)"
say() { printf '%s\n' "$*"; }
fail() { say "! $*"; : > "$BAD/$RANDOM$RANDOM"; }

tools() {
  command -v ffmpeg >/dev/null 2>&1 && command -v ffprobe >/dev/null 2>&1 && return 0
  say "installing ffmpeg ..."
  if command -v apt-get >/dev/null 2>&1; then S=""; [ "$(id -u)" = 0 ] || S="sudo"; $S apt-get update -qq >/dev/null 2>&1; $S apt-get install -y -qq ffmpeg >/dev/null 2>&1
  elif command -v brew >/dev/null 2>&1; then brew install -q ffmpeg; fi
  command -v ffmpeg >/dev/null 2>&1 || fail "ffmpeg could not be installed. Install it, then run this again."
}

packages() {
  python3 - 2>/dev/null <<'P' && return 0
import sherpa_onnx, cv2, numpy, PIL
assert hasattr(cv2, 'FaceDetectorYN')
P
  say "installing python packages ..."
  local CV="opencv-python-headless>=4.8" so x
  python3 -c "import cv2" 2>/dev/null && CV=""
  for so in "sherpa-onnx==2.0.4" sherpa-onnx; do      # the tested version first, the newest if that one does not exist for this python
    for x in "" --break-system-packages; do python3 -m pip install -q $x "$so" numpy pillow $CV >/dev/null 2>&1 && return 0; done
  done
  fail "python packages failed. Try: python3 -m pip install sherpa-onnx numpy pillow opencv-python-headless"
}

get() { # file-or-folder-that-must-exist  path-on-release
  [ -e "$M/$1" ] && return 0
  local f; f="$(basename "$2")"; say "downloading $f ..."
  if ! curl -fsSL --retry 3 -o "$M/$f.part" "$R/$2"; then rm -f "$M/$f.part"; fail "could not download $R/$2 . Allow github.com and release-assets.githubusercontent.com, or put the file in $M"; return 1; fi
  case "$f" in
    *.tar.bz2) mkdir -p "$M/.new_$1" && python3 -c "import tarfile,sys; tarfile.open(sys.argv[1]).extractall(sys.argv[2])" "$M/$f.part" "$M/.new_$1" 2>/dev/null && mv "$M/.new_$1/$1" "$M/$1" && rm -rf "$M/.new_$1" "$M/$f.part" || { rm -rf "$M/.new_$1" "$M/$f.part"; fail "could not unpack $f"; };;
    *) mv "$M/$f.part" "$M/$f";;
  esac
}

fonts() { # the two caption fonts (free, OFL) are not in the public repo: fetch them next to the skill
  local A w; A="$(cd "$(dirname "$0")/../assets" 2>/dev/null && pwd)" || return 0
  for w in ExtraBold SemiBold; do
    [ -s "$A/Montserrat-$w.ttf" ] && continue
    curl -fsSL --retry 3 -o "$A/.$w.part" "https://raw.githubusercontent.com/JulietaUla/Montserrat/master/fonts/ttf/Montserrat-$w.ttf" && mv "$A/.$w.part" "$A/Montserrat-$w.ttf" || fail "could not download Montserrat-$w.ttf"
  done
}
faces() { # the small face finder (MIT licence) is not in the public repo either
  local A B; A="$(cd "$(dirname "$0")/../assets" 2>/dev/null && pwd)" || return 0; B="$A/../../campaign-clip-editor/assets/yunet.onnx"
  [ -s "$A/yunet.onnx" ] && return 0
  [ -s "$B" ] && cp "$B" "$A/yunet.onnx" && return 0
  curl -fsSL --retry 3 -o "$A/.yunet.part" https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx && [ "$(wc -c < "$A/.yunet.part")" -gt 200000 ] && mv "$A/.yunet.part" "$A/yunet.onnx" || { rm -f "$A/.yunet.part"; fail "could not download the face finder. Allow media.githubusercontent.com, or put face_detection_yunet_2023mar.onnx as assets/yunet.onnx"; }
}
faces &
fonts &
tools & packages &
get gtcrn_simple.onnx speech-enhancement-models/gtcrn_simple.onnx &
get wespeaker_en_voxceleb_CAM++.onnx speaker-recongition-models/wespeaker_en_voxceleb_CAM++.onnx &
get UVR_MDXNET_9482.onnx source-separation-models/UVR_MDXNET_9482.onnx &
get sherpa-onnx-pyannote-segmentation-3-0 speaker-segmentation-models/sherpa-onnx-pyannote-segmentation-3-0.tar.bz2 &
get sherpa-onnx-ced-small-audio-tagging-2024-04-19 audio-tagging-models/sherpa-onnx-ced-small-audio-tagging-2024-04-19.tar.bz2 &
get sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8 asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8.tar.bz2 &
[ "$WANT" != light ] && get sherpa-onnx-whisper-turbo asr-models/sherpa-onnx-whisper-turbo.tar.bz2 &
{ [ "$WANT" = eu ] || [ "$WANT" = all ]; } && get sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8 asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8.tar.bz2 &
wait
chmod -R a+rX "$M" 2>/dev/null

if [ -z "$(ls -A "$BAD")" ]; then rm -rf "$BAD"; say "ready. models in $M"; exit 0; fi
rm -rf "$BAD"; say "NOT ready: fix the lines marked ! and run again."
[ -n "${CLAUDECODE:-}" ] && exit 1      # a cloud setup script must end with 0, or the session does not start
exit 0
