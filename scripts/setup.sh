#!/usr/bin/env bash
# Installiert HyperFrames-CLI, GSAP, Chrome Headless Shell und die Piper-Stimmen.
set -euo pipefail
cd "$(dirname "$0")/.."
npm install --no-audit --no-fund
npx hyperframes browser ensure
pip install -q -U piper-tts scipy numpy librosa yt-dlp 2>/dev/null || pip install -q -U --break-system-packages piper-tts scipy numpy librosa yt-dlp
mkdir -p /root/tts
for v in thorsten karlsson pavoque; do
  [ -f "/root/tts/de-$v-low.onnx" ] && continue
  curl -sSL "https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-de-$v-low.tar.gz" | tar xz -C /root/tts
done
