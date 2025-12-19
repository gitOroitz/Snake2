from typing import Any, Optional
from states import State

class StateManager():
    def __init__(self, state_map: dict[str, type[State]]):
        self.state_map = state_map
        self.current_state: Optional[State] = None

    def change_state(self, state_name: str):
        if state_name in self.state_map:
            self.current_state = self.state_map[state_name]()
            self.current_state.on_enter()

        else: print(f"{state_name}, does not exist.")

    def handle_events(self, events: Any):
        if self.current_state:
            new_state: str | None = self.current_state.event(events)
            if new_state:
                self.change_state(new_state)

    def update_state(self):
        if self.current_state:
            new_state: str | None = self.current_state.update()
            if new_state:
                self.change_state(new_state)

    def draw_state(self, screen: Any):
        if self.current_state:
            self.current_state.draw(screen)
