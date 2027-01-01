#!/bin/bash
# Installs the free voice, speech checker and font into ./models and ./.venv
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p models
[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/pip -q install kokoro-onnx praat-parselmouth soundfile sherpa-onnx numpy
K=https://github.com/thewh1teagle/kokoro-onnx praat-parselmouth/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s models/$f ] || { curl -sSLf -o models/$f.part $K/$f; mv models/$f.part models/$f; }; done
if [ ! -d models/sherpa-onnx-whisper-base.en ]; then curl -sSLf https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | tar xj -C models; fi
if [ ! -s models/montserrat-900.woff2 ]; then T=$(mktemp -d); (cd "$T" && npm pack @fontsource/montserrat >/dev/null 2>&1 && tar xzf *.tgz); cp "$T/package/files/montserrat-latin-900-normal.woff2" models/montserrat-900.woff2; rm -rf "$T"; fi
echo ready
