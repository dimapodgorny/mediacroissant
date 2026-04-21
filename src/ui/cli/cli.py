from src.app.event_handler import EventHandler
from src.domain.entities.song import Song
from src.domain.services.ui_service import UserInterface


class CLI(UserInterface):
    def __init__(self, event_handler: EventHandler) -> None:
        self.event_handler: EventHandler = event_handler

    def start(self):
        print("fuck you also hi welcome idk")
        self._cli_loop()

    def _cli_loop(self):
        while True:
            inp: list
            try:
                inp = input("> ").lower().split(" ")
            except Exception as e:
                print(f"error whilst reading or formatting input, try again - ({e})")
                continue

            command, args = inp[0], inp[1:]

            del inp

            match command:
                case "query":
                    if not args:
                        print(f'command "query" takes arguments, but none were given')
                        continue

                    for arg in args:
                        song = self.event_handler.get_by_id(arg)

                        if type(song) is Song:
                            print(f"{song.song_id} - {song.title}")
                        elif song is None:
                            print(f'could not find song with id "{arg}"')

                case "list" | "get_all_songs" | "songs":
                    songs = self.event_handler.get_all_songs()

                    if not songs:
                        print("no songs found, or an error occurred")
                        continue

                    for song in songs:
                        print(f"{song.song_id} - {song.title}")

                case "select":
                    if not args:
                        print(f'command "select" takes arguments, but none were given')
                        continue

                    for arg in args:
                        song = self.event_handler.get_by_id(arg)
                        if song is None:
                            print(f'could not find song with id "{arg}"')
                            continue
                        err = self.event_handler.select_song(song)
                        print(f"err: {err}")
                        if err:
                            print(f"error occurred whilst selecting song: {err}")

                case "play":
                    err = self.event_handler.start_playback()
                    if err:
                        print(f"error occurred whilst starting/resuming playback: {err}")

                case "pause":
                    err = self.event_handler.pause_playback()
                    if err:
                        print(f"error occurred whilst pausing playback: {err}")


                case "stop":
                    err = self.event_handler.stop_playback()
                    if err:
                        print(f"error occurred whilst stopping playback: {err}")

                case "quit" | "exit":
                    self.event_handler.quit()
                    print("exiting program...")
                    break

                case _:
                    print(f"unknown command: `{command}`")
                    continue


