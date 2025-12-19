from typing import Any
from states.state import State

import pygame

class Menu(State):
    def __init__(self):
        self.title_font = pygame.font.Font("assets/fonts/PixelifySans-Medium.ttf", 50)
        self.default_font = pygame.font.Font("assets/fonts/PixelifySans-Medium.ttf", 20)

        self.title = "Snake 2"
        self.action_text = "Press space to start."

    def event(self, events: list[Any]):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return "game"
        
        return None

    def update(self):
        return super().update()

    def draw(self, screen: Any):
        title_text_surface = self.title_font.render(self.title, True, (255,255,255))
        action_text_surface = self.default_font.render(self.action_text, True, (255,255,255))

        screen.fill((50,50,50))
        screen.blit(title_text_surface, (screen.get_width()/2 - title_text_surface.get_width()/2, 100))
        screen.blit(action_text_surface, (screen.get_width()/2 - action_text_surface.get_width()/2, 100 + title_text_surface.get_height() + 20))
    
    def on_enter(self):
        return super().on_enter()
    
    def on_exit(self):
        return super().on_exit()