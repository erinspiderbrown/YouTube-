#!/bin/bash
# One time in a new chat: the Python packages the build, voice and sound checks need. Safe to run again.
set -e
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
python3 -c "import torch, torchaudio" 2>/dev/null || pip install -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu
pip install -q faster-whisper opencv-contrib-python-headless pillow numpy scipy soundfile praat-parselmouth speechbrain
python3 -c "import cv2, faster_whisper, speechbrain, parselmouth, torch, scipy, soundfile, PIL; print('ready')"
