# JioTV–SS IPTV Bridge (Local M3U Server)

A small Python HTTP server for serving a playlist you own or are authorized to use to LG webOS SS IPTV over your home Wi-Fi.

> **Important:** This project does not log in to JioTV, extract private APIs/tokens, bypass DRM, or provide paid-channel streams. A Kodi add-on is not an SS IPTV playlist. Add only public/free-to-air streams or stream URLs you are independently authorized to use.

## What it does
- Serves `playlists/playlist.m3u` over your local network.
- Keeps the playlist editable as a normal M3U file.
- Does not modify your separate `ssiptv-playlist` GitHub project.
- Does not require third-party Python packages.

## Android / Termux setup
1. Install Termux from its official F-Droid or GitHub distribution.
2. In Termux, install Git and Python:
   ```sh
   pkg update -y && pkg upgrade -y
   pkg install -y git python
   ```
3. Clone this repository:
   ```sh
   git clone https://github.com/totobattery-star/jiotv-ssiptv-bridge.git
   cd jiotv-ssiptv-bridge
   ```
4. Add your authorized channels to `playlists/playlist.m3u`. Keep the first line as `#EXTM3U`. Each entry normally has an `#EXTINF` line followed by its stream URL.
5. Start the server:
   ```sh
   chmod +x scripts/*.sh
   ./scripts/start.sh
   ```

## Find the phone's Wi-Fi IP
In another Termux session run:
```sh
ip route get 1.1.1.1
```
Look for the address after `src`. On the TV, enter:
```
http://PHONE_IP:8080/playlist.m3u
```
Replace `PHONE_IP` with the phone's current Wi-Fi IP. Phone and TV must be on the same Wi-Fi network. Keep Termux and the server running while using the playlist.

## Configuration
Edit `config/settings.json` to change the bind address or port. Default is `0.0.0.0:8080`. The server serves only the playlist file and a small health endpoint at `/health`.

## Limitations
- This is a local-LAN server, not a permanent public URL. It stops when Termux/server stops, the phone sleeps aggressively, or the phone leaves Wi-Fi.
- Your phone's IP may change after reconnecting.
- Do not put passwords, OTPs, session cookies, or private account tokens in this repository or playlist.
- Stream availability and SS IPTV compatibility depend on the stream provider. This project does not test or guarantee third-party streams.

## License
No license has been added yet. All rights to third-party streams remain with their respective owners.

## Official Indian channel directory

The repository includes `catalog/official-channel-directory.json`, a directory of Doordarshan's 35 satellite channels and 17 nationally listed Akashvani services, based on the official Prasar Bharati and Akashvani directories.

Official sources:
- Doordarshan channel directory: https://prasarbharati.gov.in/en/dd-channels/
- WAVES (Prasar Bharati live TV/radio platform): https://prasarbharati.gov.in/en/waves/
- Akashvani live radio directory: https://akashvani.gov.in/radio/live.php
- Prasar Bharati AIR streaming information: https://prasarbharati.gov.in/en/livestreaming-services/

The M3U currently includes the verified DD News official YouTube live page as an initial test entry. This is a broadcaster web live page, not a raw HLS stream, so SS IPTV playback is not guaranteed. Additional channels will be added only when a direct public stream is published by the broadcaster or its redistribution is expressly authorized.

JioTV subscriber-only channels are not copied into this playlist. Use Jio's official app/service for channels whose streams are protected or restricted to its authenticated service.

## JioTV channel availability

Jio's official help page currently describes JioTV as offering 1000+ live TV channels across multiple languages. The published FAQ does not provide a complete downloadable M3U-compatible channel lineup; channel availability can change. See the official service at https://www.jiotv.com/ and Jio's FAQ at https://www.jio.com/help/faq/jioapps/jiotv/.

A researched summary of Jio's published service information is stored in `catalog/jiotv-official-service.json`. It is a reference directory, not a list of playable JioTV stream URLs.

Jio's terms license content for private personal viewing through JioTV and restrict scraping, stream capture, redistribution, retransmission, and accessing content by other means. Therefore this repository will not copy authenticated JioTV stream URLs, session tokens, cookies, private APIs, or DRM-protected streams into its M3U. Having a Jio SIM or making this repository private does not grant redistribution rights.

For JioTV channels, use the official JioTV app or website. For SS IPTV, the playlist will contain only independently published public streams or streams for which redistribution permission is available.

## Sign in to JioTV

See [docs/jiotv-official-login-guide.md](docs/jiotv-official-login-guide.md) for the official JioTV sign-in steps and important security/licensing limits. Enter your Jio number and OTP only on Jio's official app or website. The bridge does not accept OTPs or extract JioTV playback sessions, and a successful sign-in does not create an SS IPTV M3U feed.

## Official LG TV alternative: WAVES

Prasar Bharati says its WAVES service is available on LGTV and includes 35 Doordarshan channels, 40+ Akashvani radio channels, and 40+ additional TV channels across news, entertainment, movies, music and devotional categories. Check the official WAVES service on your LG TV model and region: https://wavespb.com/ and https://prasarbharati.gov.in/en/waves/.

WAVES is an independent official service, not a JioTV login bridge and not an SS IPTV M3U URL. It is a practical way to watch a broader official lineup directly on supported LG TVs without extracting protected streams.

## Import an authorized M3U / M3U8 playlist

You can merge a playlist supplied by your broadcaster/provider, or one you have explicit permission to use and redistribute, without replacing existing channels.

1. Save the authorized entries in `playlists/import.m3u` (keep `#EXTM3U` as the first line; each entry must have `#EXTINF` followed by an HTTPS stream URL).
2. Run:
   ```sh
   python scripts/merge_authorized_playlist.py
   ```
3. The script adds new HTTPS entries and skips duplicate URLs. It does not delete existing entries.
4. Restart the bridge if it is running, then refresh the playlist in SS IPTV.

This importer reads a local file only. It does not harvest GitHub playlists, access Stalker/Ministra portals, collect MAC addresses or passwords, or bypass provider authentication/DRM. If your provider offers an official M3U URL or export for your subscription, use that export and follow the provider's terms. Do not paste OTPs, passwords, MAC credentials, cookies, or session tokens into public GitHub files.

## Large external playlist collections

This repository now keeps a directory of external playlist providers in `catalog/external-playlist-sources.json`. The playlists remain hosted by their original maintainers; they are not copied or mirrored here. Publicly reachable does not automatically mean every entry is licensed for redistribution.

Sources listed:
- Nexonic IPTV All (publisher reports 4,594 channels): https://nexonic-technologies.github.io/nexonic-iptv/playlists/all.m3u
- Nexonic IPTV Verified: https://nexonic-technologies.github.io/nexonic-iptv/playlists/verified.m3u
- legalFreeIPTVplaylist Live: https://biskyt.github.io/legalFreeIPTVplaylist/live.m3u
- Free-TV IPTV: https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8
- iptv-org All: https://iptv-org.github.io/iptv/index.m3u

For SS IPTV, add these as separate external playlists in Settings → Content → External playlists → Add. Start with the publisher's Verified list or a country-specific subset to reduce loading time and avoid dead links. These are third-party sources and may contain streams unavailable in your region or incompatible with your TV.

This project does not mirror or repackage protected pay-TV, JioTV authenticated streams, Stalker/Ministra portal credentials, private session URLs, or DRM-protected channels.

## Combined SS IPTV playlist

The main `playlists/playlist.m3u` now combines the HTTPS entries imported from:
- Nexonic IPTV All: 4,484 entries
- IPTV-org All: 5,488 additional unique entries
- Total after URL de-duplication: 9,973 entries (including the existing DD News entry)

The merge retained the source attribution in `tvg-source`, skipped duplicate URLs, limited imports to HTTPS, and excluded URLs whose query strings contain common credential/session-token parameter names. This is not a live health check, legal clearance for each underlying broadcast, or a guarantee of playback in every country/device. Source playlist links and details are recorded in `catalog/external-playlist-sources.json`.

Two other requested sources are listed as separate external playlists rather than mirrored into this repository:
- Legal Free IPTV Live: https://biskyt.github.io/legalFreeIPTVplaylist/live.m3u (publisher documents owner permissions per entry; the generated playlist could not be retrieved via the connected GitHub file source during this update).
- Free-TV IPTV: https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8 (kept external because no explicit data redistribution licence was located in its repository).

To use those additional two collections, add them as separate External playlists in SS IPTV. Do not assume that a public URL authorizes redistribution of the underlying broadcast.

## Private Xtream Codes subscription (local Termux only)

For a provider account you are authorized to use, run `python scripts/fetch_provider_playlist.py`. The script prompts for the provider URL, username, and a hidden password prompt; it does not save the password separately. It saves the returned M3U to `playlists/provider-private.m3u`, which is ignored by Git.

Start the bridge and use `http://PHONE_IP:8080/provider.m3u` in SS IPTV. This endpoint is available only while the Termux server is running and your TV and phone are on the same trusted Wi-Fi network. The local HTTP endpoint has no separate password protection; do not use it on public/shared Wi-Fi. The playlist may contain account-bearing stream URLs, so do not upload, publish, or share it. Provider endpoint formats vary; if the standard `/get.php?username=...&password=...&type=m3u_plus&output=ts` request is rejected, ask the provider for its official M3U export details. This tool does not bypass subscriptions, DRM, or provider access controls.
