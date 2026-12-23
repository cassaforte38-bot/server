# Music Assistant — Snapcast startup fix (Home Assistant add-on)

This add-on runs the official Music Assistant Server 2.11.1 image with the narrowly scoped Snapcast startup fix from commit `c2dc276ccdf68b19bc9cd7aaaabe6b34d54af47e`.

## Important migration warning

This is a separate add-on (slug: `music_assistant_snapcast`), not an in-place update of the official `music_assistant` add-on. Home Assistant gives it a separate persistent `/data` directory. Do not start it alongside the official add-on: both use host networking and the same ports.

Before switching, make a fresh Home Assistant add-on backup of the official Music Assistant add-on and verify a supported way to restore/copy its complete `/data` into this add-on's data directory. Do not uninstall the official add-on or delete its data. The existing official add-on must remain available for rollback.

## Image

`ghcr.io/cassaforte38-bot/music-assistant-haos:2.11.1-snapcast1`

Only `linux/amd64` is published by this build.
