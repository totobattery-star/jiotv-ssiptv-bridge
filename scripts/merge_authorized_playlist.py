#!/usr/bin/env python3
"""Merge a user-supplied, authorized M3U/M3U8 file into the bridge playlist.

This intentionally reads local files only. It does not scrape GitHub, access
Stalker/Ministra portals, collect credentials, or fetch protected streams.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
MAIN = ROOT / "playlists" / "playlist.m3u"
IMPORT = ROOT / "playlists" / "import.m3u"
URL_RE = re.compile(r"^https://", re.IGNORECASE)


def parse_entries(path: Path):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    entries = []
    pending = None
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("#EXTM3U") or line.startswith("# "):
            continue
        if line.startswith("#EXTINF:"):
            pending = [line]
        elif line.startswith("#"):
            if pending is not None:
                pending.append(line)
        elif pending is not None:
            if URL_RE.match(line):
                entries.append((pending, line))
            pending = None
    return entries


def main():
    if not IMPORT.exists():
        print(f"Create {IMPORT} and paste your provider/broadcaster-authorized M3U entries into it.")
        sys.exit(2)
    if not MAIN.exists():
        MAIN.write_text("#EXTM3U\n", encoding="utf-8")

    existing = parse_entries(MAIN)
    incoming = parse_entries(IMPORT)
    seen = {url for _, url in existing}
    added = []
    for metadata, url in incoming:
        if url not in seen:
            added.append((metadata, url))
            seen.add(url)

    if not added:
        print("No new HTTPS M3U entries found. Existing playlist unchanged.")
        return

    with MAIN.open("a", encoding="utf-8") as out:
        for metadata, url in added:
            out.write("\n".join(metadata) + "\n" + url + "\n")
    print(f"Added {len(added)} new entries. Existing entries were preserved.")
    print(f"Playlist: {MAIN}")


if __name__ == "__main__":
    main()
