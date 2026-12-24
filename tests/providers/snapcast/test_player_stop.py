"""Tests for stopping playback on a Snapcast player."""

from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock

from music_assistant.providers.snapcast.player import SnapCastPlayer


async def _stop(other_groups: list[SimpleNamespace]) -> tuple[SimpleNamespace, MagicMock, MagicMock]:
    """Stop a player whose group plays stream music-1; return group, stream and provider."""
    ma_stream = MagicMock(stream_id="music-1", stream_name="Music Assistant - test")
    group = SimpleNamespace(stream="music-1")

    async def set_stream(stream_id: str) -> None:
        group.stream = stream_id

    group.set_stream = set_stream
    provider = MagicMock()
    provider.ensure_player_owned_group = AsyncMock(return_value=group)
    provider.get_snap_ma_stream = lambda name: ma_stream if name == "music-1" else None
    provider.delete_ma_stream = AsyncMock()
    provider._snapserver.groups = [group, *other_groups]
    player = SnapCastPlayer.__new__(SnapCastPlayer)
    player._protocol_id = "player_1"
    player._player = None
    player._provider = provider
    player.snap_client = SimpleNamespace(group=group)
    player.poke_player_update = MagicMock()  # type: ignore[method-assign]

    await player.stop()
    return group, ma_stream, provider


async def test_stop_deletes_the_tcp_source_after_the_last_group_leaves() -> None:
    """The next Play must register a fresh TCP source after the final group stops."""
    group, ma_stream, provider = await _stop(other_groups=[])

    assert group.stream == "default"
    provider.delete_ma_stream.assert_awaited_once_with(ma_stream.stream_name)


async def test_stop_keeps_a_stream_used_by_other_groups() -> None:
    """A stream shared with other groups must remain registered and active."""
    _, _, provider = await _stop(other_groups=[SimpleNamespace(stream="music-1")])

    provider.delete_ma_stream.assert_not_awaited()
