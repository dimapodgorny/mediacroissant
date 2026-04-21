import vlc
from pathlib import Path


class PlaybackEngine:
    def __init__(self):
        self._instance: vlc.Instance = vlc.Instance()
        self._player: vlc.MediaPlayer = self._instance.media_player_new()
        self._media = None


    def load(self, file_path: Path) -> Exception | None:
        try:
            self._media = self._instance.media_new(str(file_path))
            self._player.set_media(self._media)
        except Exception(f"error loading media from path {str(file_path)}") as err:
            return err

    def play(self) -> Exception | None:
        try:
            self._player.play()
        except Exception as err:
            return err

    def pause(self) -> Exception | None:
        try:
            self._player.pause()
        except Exception as err:
            return err

    def stop(self) -> Exception | None:
        try:
            self._player.stop()
        except Exception as err:
            return err