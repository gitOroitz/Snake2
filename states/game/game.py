from typing import Any
import pygame
import random
import math

from states.state import State

class Game(State):
    def __init__(self):
        self.screen = pygame.display.get_surface()
        self.width, self.height = int(self.screen.get_width() / 20) - 10,  int(self.screen.get_height() / 20) - 10 

        self.score_font = pygame.font.Font("assets/fonts/PixelifySans-Medium.ttf", 120)

        self.tick_count = 0
        self.time_paused = False
        self.blink_timer = 0

        self.snake_color = (255,255,255)

    def event(self, events: list[Any]):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "menu"
                if event.key == pygame.K_UP:
                    self.snake_current_direction = "UP"
                if event.key == pygame.K_DOWN:
                    self.snake_current_direction = "DOWN"
                if event.key == pygame.K_LEFT:
                    self.snake_current_direction = "LEFT"
                if event.key == pygame.K_RIGHT:
                    self.snake_current_direction = "RIGHT"
                
        return None
    
    def update(self) -> None | str:
        self.tick_count += 1
        if self.tick_count == 5:
            self.tick_count = 0

            if self.time_paused:
                if self.snake_color == (255,255,255):
                    self.snake_color = (0,255,0)
                else: self.snake_color = (255,255,255)
                self.blink_timer += 1

                if self.blink_timer >= 5:
                    self.blink_timer = 0
                    self.time_paused = False

                return None
            
            self.snake_color = (0,255,0)
            head_x, head_y = self.snake[0]
            dir_x, dir_y = self.snake_possible_directions[self.snake_current_direction]
            new_head = (head_x + dir_x, head_y + dir_y)

            # Colisión con bordes
            if not self._on_bounds(*new_head):
                return "menu"

            # Colisión con sí misma
            if new_head in self.snake:
                return "menu"

            # Mover serpiente
            self.snake.insert(0, new_head)

            # Mover comida
            if self.score > 5:
                if self._distance(self.food, self.snake[0]) == 4 and random.random() < self._score_to_prob():
                    self.food = self._random_position()

            # Comer comida
            if new_head == self.food:
                self.time_paused = True
                self.blink_timer = 0
                self.score += 1
                self.food = self._random_position()
            else:
                self.snake.pop()  # quitar cola si no comió

        return None
        
    def draw(self, screen: pygame.Surface):
        # DIbujar tablero.
        board_surface = pygame.Surface((self.width * 20, self.height * 20), pygame.SRCALPHA)

        screen.fill((50, 50, 50))
        board_surface.fill((60,60,60))

        # Dibujar HUD (Dentro del tablero).
        score_text_surface = self.score_font.render(f"{self.score}", True, (50,50,50))
        score_text_rect = score_text_surface.get_rect()
        score_text_rect.center = board_surface.get_rect().center
        board_surface.blit(score_text_surface, score_text_rect)

        # Dibujar serpiente (Dentro del tablero).
        for segment in self.snake:
            pygame.draw.rect(board_surface, self.snake_color, (segment[0]*20, segment[1]*20, 20, 20))

        # Dibujar comida (Dentro del tablero).
        pygame.draw.rect(board_surface, (255,0,0), (self.food[0]*20, self.food[1]*20, 20, 20))

        board_rect = board_surface.get_rect()
        board_rect.center = screen.get_rect().center

        screen.blit(board_surface, board_rect)

    
    def on_enter(self):
        self.board = [[None for _ in range(self.width)] for _ in range(self.height)]
        self.snake = [(0,0), (-1,0)]
        self.snake_possible_directions = {
            "UP": (0,-1),
            "DOWN": (0,1),
            "LEFT": (-1,0),
            "RIGHT": (1,0)
        }
        self.snake_current_direction = "RIGHT"
        self.food = self._random_position()
        self.score = 0

    def on_exit(self):
        return super().on_exit()
    
    def _random_position(self):
        while True:
            x = random.randint(0, self.width-1)
            y = random.randint(0, self.height-1)
            if (x, y) not in self.snake:
                return (x, y)

    def _on_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height
    
    def _distance(self, a: tuple[int, int], b: tuple[int, int]) -> int:
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    
    def _score_to_prob(self, factor: float = 0.1, max_val: float = 0.5) -> float:
        return max_val * (1 - math.exp(-factor * self.score))