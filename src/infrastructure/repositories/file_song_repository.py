import json
from pathlib import Path

from src.domain.entities.song import Song
from src.domain.repositories.song_repository import SongRepository


class FileSongRepository(SongRepository):
    def __init__(self):
        super().__init__()
        self.songs: list[Song] = []
        self.media_path: Path = Path("./media")

        self.__update_songs__()

    KNOWN_FILE_TYPES: list[str] = ["*.flac", "*.wav", "*.mp3"]

    def get_by_id(self, song_id: int) -> Song | None:
        song_id: int = int(song_id)
        for s in self.songs:
            if s.song_id == song_id:
                return s
        return None

    def get_all(self) -> list[Song]:
        return self.songs


    def __update_songs__(self) -> None:
        self.songs = []

        path = self.media_path / "songs.json"
        with path.open(mode="r", encoding="utf-8") as f:
            song_data = json.load(f)

        for song_id, entry in song_data.items():
            song_id: int = int(song_id)  # ensure `song_id` is integer

            entry_media_filepaths: list[Path] = []

            for file_type in self.KNOWN_FILE_TYPES:
                for file in Path(self.media_path).glob(file_type):
                    if file.name.rsplit(".", 1)[0] == str(song_id):
                        entry_media_filepaths.append(file)

            self.songs.append(Song(
                song_id=song_id,
                title=entry.get("title", ""),
                artist=entry.get("artist", ""),
                media_paths=entry_media_filepaths
            ))



