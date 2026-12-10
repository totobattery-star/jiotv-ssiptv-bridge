#!/usr/bin/env python3
"""Fetch a subscriber-authorized Xtream M3U playlist locally.

Credentials are prompted interactively and are never written to disk.
The resulting account-specific playlist is git-ignored.
"""
from getpass import getpass
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, urlencode
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
import json
import sys

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "playlists" / "provider-private.m3u"
UA = "LocalM3UBridge/1.1"


def request_bytes(url, accept="*/*"):
    req = Request(url, headers={"User-Agent": UA, "Accept": accept})
    with urlopen(req, timeout=35) as response:
        return response.status, response.read(50 * 1024 * 1024 + 1)


def main():
    base = input("Provider server URL [http://livebox.pro]: ").strip() or "http://livebox.pro"
    parsed = urlsplit(base)
    if parsed.scheme not in ("http", "https") or not parsed.netloc or parsed.username or parsed.password:
        raise SystemExit("Enter a valid http(s) server URL without embedded credentials.")
    root = urlunsplit((parsed.scheme, parsed.netloc, parsed.path.rstrip("/"), "", ""))
    username = input("Xtream username: ").strip()
    password = getpass("Xtream password (hidden): ")
    if not username or not password:
        raise SystemExit("Username and password are required.")

    auth_query = urlencode({"username": username, "password": password})
    print("Checking the provider's standard Xtream account endpoint...")
    try:
        status, account_data = request_bytes(root + "/player_api.php?" + auth_query, "application/json,*/*")
    except HTTPError as exc:
        if exc.code == 404:
            raise SystemExit("HTTP 404 from /player_api.php. This server address/path does not expose the standard Xtream API. Ask your provider for the exact Xtream server URL including port/path or its official M3U export URL.")
        raise SystemExit(f"Account endpoint returned HTTP {exc.code}.")
    except (URLError, TimeoutError) as exc:
        raise SystemExit(f"Could not reach provider: {exc}")

    if len(account_data) > 50 * 1024 * 1024:
        raise SystemExit("Unexpectedly large account response.")
    try:
        account = json.loads(account_data.decode("utf-8-sig", errors="replace"))
    except (ValueError, UnicodeDecodeError):
        raise SystemExit("The account endpoint did not return Xtream JSON. Ask the provider for its exact Xtream server URL.")
    user_info = account.get("user_info", {}) if isinstance(account, dict) else {}
    if user_info.get("auth") in (0, "0", False):
        raise SystemExit("The Xtream endpoint responded, but rejected authentication. Verify the credentials with the provider.")
    print("Xtream account endpoint responded. Requesting the M3U export...")

    playlist_query = urlencode({"username": username, "password": password, "type": "m3u_plus", "output": "ts"})
    try:
        _, data = request_bytes(root + "/get.php?" + playlist_query, "audio/x-mpegurl,application/vnd.apple.mpegurl,*/*")
    except HTTPError as exc:
        raise SystemExit(f"HTTP {exc.code} from /get.php although the account endpoint responded. Ask the provider for the supported M3U export path/format; this script will not guess private API routes.")
    except (URLError, TimeoutError) as exc:
        raise SystemExit(f"Playlist request failed: {exc}")

    if len(data) > 50 * 1024 * 1024:
        raise SystemExit("Playlist exceeds the 50 MB safety limit.")
    playlist = data.decode("utf-8-sig", errors="replace")
    if not playlist.lstrip().startswith("#EXTM3U"):
        raise SystemExit("The provider response was not an M3U playlist. Ask for the official M3U export URL.")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(playlist, encoding="utf-8")
    count = sum(line.startswith("#EXTINF:") for line in playlist.splitlines())
    print(f"Saved private playlist locally: {OUTPUT}")
    print(f"Channel entries: {count}")
    print("Do not upload or share this file; its stream URLs may contain account credentials.")


if __name__ == "__main__":
    main()
