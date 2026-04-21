from dataclasses import dataclass, field

from pathlib import Path


@dataclass
class Song:
    song_id: int
    title: str = ""
    artist: str = ""
    media_paths: list[Path] = field(default_factory=list)
