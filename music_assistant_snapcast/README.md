# Music Assistant — Snapcast source lifecycle fix (Home Assistant add-on)

This add-on runs the official Music Assistant Server 2.11.1 image with two
focused changes in the Snapcast player:

- On Play, it waits for the FFmpeg streaming task to start before assigning the
  Snapcast stream to the group, including when the group was on the default stream
  after Stop.
- On Stop, after the last Snapcast group leaves a Music Assistant stream, it
  deletes that stream and its TCP source. The next Play creates a fresh stream
  source instead of reusing the previous TCP listener.

The Snapcast stream implementation (ma_stream.py) and Music Assistant audio
processing/filter pipeline are not modified. This image does not change player
volume, bass/treble settings, or the WT32 firmware.

## Important migration warning

This is a separate add-on (slug: music_assistant_snapcast), not an in-place
update of the official music_assistant add-on. Home Assistant gives it a
separate persistent /data directory. Do not start it alongside the official
add-on: both use host networking and the same ports.

Before switching, make a fresh Home Assistant add-on backup of the official
Music Assistant add-on and verify a supported way to restore/copy its complete
/data into this add-on's data directory. Do not uninstall the official add-on
or delete its data. The existing official add-on must remain available for rollback.

## Image

ghcr.io/cassaforte38-bot/music-assistant-haos:2.11.1-snapcast3

Only linux/amd64 is published by this build.
