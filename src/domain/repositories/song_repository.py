from abc import ABC, abstractmethod

from src.domain.entities.song import Song

class SongRepository(ABC):
    def __init__(self) -> None:
        self.songs: list[Song]

    @abstractmethod
    def get_by_id(self, song_id: int) -> Song:
        pass

    @abstractmethod
    def get_all(self) -> list[Song]:
        pass

    @abstractmethod
    def __update_songs__(self) -> None:
        pass