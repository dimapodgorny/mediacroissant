from enum import Enum, auto

from pathlib import Path

from src.domain.entities.song import Song
from src.infrastructure.playback.playback_engine import PlaybackEngine

class PlaybackState(Enum):
    STOPPED = auto()
    LOADED = auto()
    PLAYING = auto()
    PAUSED = auto()


def get_media_file_from_song(song: Song) -> Path | None:
    return song.media_paths[0] if song.media_paths else None


class PlaybackService:
    def __init__(self, playback_engine: PlaybackEngine):
        self.engine: PlaybackEngine = playback_engine

        self.current_state: PlaybackState = PlaybackState.STOPPED
        self.current_song: Song | None = None
        self.queue: list[Song] = []

    def select(self, song: Song) -> Exception | None:
        if not self.current_state == PlaybackState.STOPPED:
            self.stop()

        self.current_state = PlaybackState.LOADED
        return self.engine.load(get_media_file_from_song(song))

    def play(self) -> Exception | None:
        if self.current_state == PlaybackState.STOPPED:
            return Exception("BrainDamagedUserError")

        return self.engine.play()

    def pause(self) -> Exception | None:
        if self.current_state == PlaybackState.STOPPED:
            return Exception("BrainDamagedUserError")

        self.current_state = PlaybackState.PAUSED
        return self.engine.pause()

    def stop(self) -> Exception | None:
        if self.current_state == PlaybackState.STOPPED:
            return

        self.engine.stop()
        self.current_state = PlaybackState.STOPPED
        self.current_song = None

