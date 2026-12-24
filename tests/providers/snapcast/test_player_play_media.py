"""Tests for starting playback on a Snapcast player."""

from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock

import pytest

from music_assistant.providers.snapcast.player import SnapCastPlayer


@pytest.mark.parametrize(
    ("initial_stream", "expected_set_streams"),
    [
        ("music-1", ["default", "music-1"]),
        ("default", ["music-1"]),
    ],
)
async def test_play_media_waits_for_the_new_run_before_attaching(
    initial_stream: str, expected_set_streams: list[str]
) -> None:
    """Play waits on both replay and first attachment from the default stream."""
    group = SimpleNamespace(name="player_1", stream=initial_stream, clients=[])
    set_streams: list[str] = []

    async def set_stream(stream_id: str) -> None:
        set_streams.append(stream_id)
        group.stream = stream_id

    group.set_stream = set_stream
    stream_on_start: list[str] = []

    async def wait_for_started(**_: float) -> None:
        stream_on_start.append(group.stream)

    ma_stream = MagicMock(stream_id="music-1")
    ma_stream.start_stream = AsyncMock()
    ma_stream.wait_for_started = wait_for_started
    provider = MagicMock()
    provider.get_snapcast_media_stream = AsyncMock(return_value=ma_stream)
    provider.ensure_player_owned_group = AsyncMock(return_value=group)
    player = SnapCastPlayer.__new__(SnapCastPlayer)
    player._protocol_id = "player_1"
    player._player = None
    player._provider = provider
    player._announcement_clip_playing = False
    player.snap_client = SimpleNamespace(group=group)
    player.poke_player_update = MagicMock()  # type: ignore[method-assign]

    await player.play_media(MagicMock())

    assert stream_on_start == ["default"]
    assert set_streams == expected_set_streams
