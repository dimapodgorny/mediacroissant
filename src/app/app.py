from src.app.app_container import AppContainer
from src.app.event_handler import EventHandler
from src.ui.cli.cli import CLI
from src.app.bootstrap import Build
#from src.ui.gui.gui import GUI

class App:
    def __init__(self):
        self.app_container: AppContainer | None = None

    def run(self, do_cli: bool):
        self.app_container = Build().build(cli=do_cli)

        self.app_container.user_interface.start()

