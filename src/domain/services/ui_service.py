from abc import ABC, abstractmethod

class UserInterface(ABC):
    @abstractmethod
    def start(self) -> None:
        pass