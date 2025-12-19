from abc import ABC, abstractmethod
from typing import Any

class State(ABC):
    @abstractmethod
    def event(self, events: list[Any]) -> str | None:
        return None

    @abstractmethod
    def update(self)  -> None | str:
        pass

    @abstractmethod
    def draw(self, screen: Any)  -> None:
        pass

    @abstractmethod
    def on_enter(self)  -> None:
        pass

    @abstractmethod
    def on_exit(self)  -> None:
        pass