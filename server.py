#!/usr/bin/env python3
"""Serve a user-maintained M3U playlist on the local network."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import mimetypes

ROOT = Path(__file__).resolve().parent
SETTINGS_FILE = ROOT / "config" / "settings.json"
PLAYLIST_FILE = ROOT / "playlists" / "playlist.m3u"


def load_settings():
    defaults = {"host": "0.0.0.0", "port": 8080}
    try:
        data = json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
        defaults.update(data)
    except FileNotFoundError:
        pass
    except (json.JSONDecodeError, OSError) as exc:
        raise SystemExit(f"Cannot read {SETTINGS_FILE}: {exc}")
    host = str(defaults["host"])
    port = int(defaults["port"])
    if not 1 <= port <= 65535:
        raise SystemExit("Port must be between 1 and 65535.")
    return host, port


class Handler(BaseHTTPRequestHandler):
    server_version = "LocalM3UBridge/1.0"

    def do_GET(self):
        if self.path == "/health":
            body = b'{"status":"ok"}\n'
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if self.path in ("/", "/playlist.m3u"):
            playlist_path = PLAYLIST_FILE
        elif self.path == "/provider.m3u":
            playlist_path = ROOT / "playlists" / "provider-private.m3u"
        else:
            self.send_error(404, "Not found")
            return

        try:
            body = playlist_path.read_bytes()
        except OSError:
            self.send_error(404 if not playlist_path.exists() else 500, "Playlist file is missing or unreadable")
            return

        if not body.lstrip().startswith(b"#EXTM3U"):
            self.send_error(500, "Playlist must begin with #EXTM3U")
            return

        self.send_response(200)
        self.send_header("Content-Type", "audio/x-mpegurl; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args))


def main():
    host, port = load_settings()
    if not PLAYLIST_FILE.exists():
        raise SystemExit(f"Playlist not found: {PLAYLIST_FILE}")
    server = ThreadingHTTPServer((host, port), Handler)
    print(f"Serving {PLAYLIST_FILE}")
    print(f"Playlist: http://PHONE_IP:{port}/playlist.m3u")
    if (ROOT / "playlists" / "provider-private.m3u").exists():
        print(f"Private provider playlist: http://PHONE_IP:{port}/provider.m3u")
    print(f"Health:   http://PHONE_IP:{port}/health")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
