import pygame

from state_manager import StateManager
from states import State, Game, Menu

SCREEN_X, SCREEN_Y = 500, 500

STATE_MAP: dict[str, type[State]] = {
    "menu": Menu,
    "game": Game
}

pygame.init()
screen = pygame.display.set_mode((SCREEN_X, SCREEN_Y))
clock = pygame.time.Clock()
sm = StateManager(STATE_MAP)

sm.change_state("menu")

running = True
while running:
    dt = clock.tick(60) / 1000

    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False

    sm.handle_events(events)
    sm.update_state()
    sm.draw_state(screen)

    pygame.display.flip()

pygame.quit()