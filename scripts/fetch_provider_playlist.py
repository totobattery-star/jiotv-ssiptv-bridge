#!/usr/bin/env python3
"""Fetch an M3U playlist using a subscriber's own Xtream Codes account.

Credentials are prompted interactively and are not saved by this script.
The returned playlist is written to a git-ignored local file.
"""
from getpass import getpass
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, urlencode
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "playlists" / "provider-private.m3u"


def main():
    base = input("Provider server URL [http://livebox.pro]: ").strip() or "http://livebox.pro"
    parsed = urlsplit(base)
    if parsed.scheme not in ("http", "https") or not parsed.netloc or parsed.username or parsed.password:
        raise SystemExit("Enter a valid http(s) server URL without embedded credentials.")
    base_url = urlunsplit((parsed.scheme, parsed.netloc, parsed.path.rstrip("/"), "", ""))
    username = input("Xtream username: ").strip()
    password = getpass("Xtream password (hidden): ")
    if not username or not password:
        raise SystemExit("Username and password are required.")

    query = urlencode({"username": username, "password": password, "type": "m3u_plus", "output": "ts"})
    url = base_url + "/get.php?" + query
    request = Request(url, headers={"User-Agent": "LocalM3UBridge/1.0", "Accept": "audio/x-mpegurl,*/*"})
    try:
        with urlopen(request, timeout=45) as response:
            data = response.read(50 * 1024 * 1024 + 1)
    except HTTPError as exc:
        raise SystemExit(f"Provider returned HTTP {exc.code}. Check server address and subscription details.")
    except (URLError, TimeoutError) as exc:
        raise SystemExit(f"Could not reach provider: {exc}")

    if len(data) > 50 * 1024 * 1024:
        raise SystemExit("Playlist exceeds the 50 MB safety limit.")
    text = data.decode("utf-8-sig", errors="replace")
    if not text.lstrip().startswith("#EXTM3U"):
        preview = text[:180].replace("\\n", " ")
        raise SystemExit("Provider did not return an M3U playlist. Check the URL/credentials or ask provider for its official M3U export. Response starts: " + preview)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    count = sum(1 for line in text.splitlines() if line.startswith("#EXTINF:"))
    print(f"Saved private provider playlist locally: {OUTPUT}")
    print(f"Channel entries: {count}")
    print("Credentials were not saved separately. Keep this file private; stream URLs may contain account credentials.")
    print("Do not upload this file to GitHub or share its contents.")


if __name__ == "__main__":
    main()
