#!/data/data/com.termux/files/usr/bin/bash
set -eu
pkg update -y
pkg install -y python
cd "$(dirname "$0")/.."
chmod +x scripts/start.sh scripts/install.sh
python -m py_compile server.py
echo "Setup complete. Add authorized entries to playlists/playlist.m3u, then run ./scripts/start.sh"
