from src.app.event_handler import EventHandler
from src.app.app_container import AppContainer
from src.domain.repositories.song_repository import SongRepository
from src.domain.services.playback_service import PlaybackService
from src.infrastructure.playback.playback_engine import PlaybackEngine
from src.infrastructure.repositories.file_song_repository import FileSongRepository
from src.ui.cli.cli import CLI
from src.ui.gui.gui import GUI


class Build:
    @staticmethod
    def build(cli: bool = False) -> AppContainer:
        song_repository = Build.file_song_repository()
        playback_engine = Build.playback_engine()
        playback_service = Build.playback_service(engine=playback_engine)
        event_handler = Build.event_handler(playback_service=playback_service, song_repository=song_repository)
        user_interface = Build.cli(event_handler=event_handler) \
            if cli \
            else Build.gui(_event_handler=event_handler)

        return AppContainer(user_interface=user_interface, event_handler=event_handler)


    @staticmethod
    def file_song_repository() -> FileSongRepository:
        file_song_repository = FileSongRepository()
        return file_song_repository

    @staticmethod
    def playback_engine() -> PlaybackEngine:
        playback_engine = PlaybackEngine()
        return playback_engine

    @staticmethod
    def playback_service(engine: PlaybackEngine) -> PlaybackService:
        playback_service = PlaybackService(playback_engine=engine)
        return playback_service

    @staticmethod
    def event_handler(playback_service: PlaybackService, song_repository: SongRepository) -> EventHandler:
        event_handler = EventHandler(playback_service=playback_service, song_repository=song_repository)
        return event_handler

    @staticmethod
    def cli(event_handler: EventHandler) -> CLI:
        cli = CLI(event_handler=event_handler)
        return cli

    # GUI not implemented
    @staticmethod
    def gui(_event_handler: EventHandler) -> GUI:
        raise ReferenceError("GUI not implemented. Aborting and exiting program...")
        gui = GUI()
        gui.event_handler = _event_handler
        return gui