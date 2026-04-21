from src.app.event_handler import EventHandler
from src.domain.repositories.song_repository import SongRepository
from src.domain.services.playback_service import PlaybackService
from src.ui.cli.cli import CLI
from src.ui.gui.gui import GUI


class AppContainer:
    def __init__(self,
                 user_interface: CLI | GUI,
                 event_handler: EventHandler,
                 ):

        self.user_interface : CLI | GUI = user_interface
        self.event_handler : EventHandler = event_handler

