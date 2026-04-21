from src.domain.entities.song import Song
from src.domain.repositories.song_repository import SongRepository
from src.domain.services.playback_service import PlaybackService

class EventHandler:
    def __init__(self, playback_service: PlaybackService, song_repository: SongRepository):
        self.playback_service: PlaybackService = playback_service
        self.song_repository: SongRepository = song_repository

    # Queries
    def get_by_id(self, song_id: int) -> Song | None:
        return self.song_repository.get_by_id(song_id)

    def get_all_songs(self) -> list[Song]:
        return self.song_repository.get_all()

    # Commands/actions
    def select_song(self, song: Song) -> Exception | None:
        return self.playback_service.select(song)

    def start_playback(self) -> Exception | None:
        return self.playback_service.play()

    def pause_playback(self) -> Exception | None:
        return self.playback_service.pause()

    def stop_playback(self) -> Exception | None:
        return self.playback_service.stop()

    @staticmethod
    def quit():
        quit(0)