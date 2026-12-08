# JioTV official sign-in guide

This project can serve authorized M3U streams to SS IPTV. It does not provide a JioTV login proxy or convert a JioTV account into M3U stream URLs.

## Sign in safely

1. Open the official JioTV website: https://www.jiotv.com/ (where available for your device/browser), or install the official JioTV app from the supported app store.
2. Enter your Jio mobile number only on the official JioTV sign-in screen.
3. Complete the OTP verification on the official JioTV screen.
4. Watch channels inside the official JioTV service, subject to your account, subscription and device eligibility.

Never enter your Jio OTP, password, service ID, cookies, or session tokens into Termux, this repository, an M3U playlist, or an unofficial login form. Do not send those credentials to anyone.

## Why this does not create an SS IPTV playlist

JioTV's terms grant a limited, personal, non-transferable license to use JioTV and its content through JioTV on permitted devices. The terms restrict reverse engineering, scraping, stream capture, retransmission, and accessing content by means other than JioTV unless Jio expressly authorizes it.

A successful JioTV sign-in therefore does not grant this bridge permission to extract or redistribute JioTV playback URLs. This project will not implement OTP capture, session-cookie/token extraction, private API scraping, DRM circumvention, or a proxy for protected JioTV streams.

## What the bridge can do

- Serve direct M3U streams that their broadcaster/provider publishes for public playback and redistribution, or that you have written permission to use.
- Keep channel groups and metadata organized for SS IPTV.
- Provide links to official broadcaster services for viewing in a supported browser/app.

## Official references

- JioTV web: https://www.jiotv.com/
- JioTV web FAQ: https://apigw.jio.ril.com/help/jiotvweb/faqs/
- JioTV terms: https://www.jio.com/jcms/en-in/jiotv-premium-plan-recharge-terms-and-conditions/
