import pygame
from typing import Any
from models import State
from .player import Player
from .board import Board

# Colores por jugador
PLAYER_COLORS = {
    0: (50, 50, 50),   # vacío
    1: (255, 0, 0),    # jugador 1
    2: (0, 255, 0)     # jugador 2
}

BOARD_COLOR = (200, 200, 200)
BG_COLOR = (50, 50, 50)

class Game(State):
    def on_enter(self) -> None:
        self.cell_size = 100
        self.board = Board(3,3, self.cell_size)
        self.players = [Player(1), Player(2)]
        self.active_player_idx = 0
        self.turn_count = 0

        self.default_font = pygame.font.Font("assets/fonts/PixelifySans-Medium.ttf", 30)

    def on_exit(self) -> None:
        return super().on_exit()

    def active_player(self) -> Player:
        return self.players[self.active_player_idx]

    def event(self, events: list[Any]) -> str | None:
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.handle_click(event.pos)

        if self.turn_count == 9:
            return "main_menu"
        
        return None

    def handle_click(self, mouse_pos: tuple[int, int]) -> None:
        b_width, b_height = self.board.width, self.board.height
        board_rect = pygame.Rect(0, 0, b_width, b_height)
        
        screen_rect = pygame.display.get_surface().get_rect()
        board_rect.center = screen_rect.center

        if board_rect.collidepoint(mouse_pos):
            # Posición relativa dentro del tablero
            x = mouse_pos[0] - board_rect.x
            y = mouse_pos[1] - board_rect.y
            col = x // self.cell_size
            row = y // self.cell_size

            if self.board.grid[row][col] == 0:
                # Cambiar estado de la celda. Si esta = 0.
                self.board.grid[row][col] = self.active_player().id

                # Cambiar turno al jugador activo si quieres seguirlo
                self.active_player_idx = (self.active_player_idx + 1) % len(self.players)

                self.turn_count += 1

    def update(self) -> None | str:
        return super().update()

    def draw(self, screen: Any) -> None:
        rows, cols = len(self.board.grid), len(self.board.grid[0])
        game_surface = pygame.Surface((cols * self.cell_size, rows * self.cell_size))
        game_surface.fill(BOARD_COLOR)

        # Dibujar celdas
        for y, row in enumerate(self.board.grid):
            for x, cell in enumerate(row):
                rect = pygame.Rect(x * self.cell_size, y * self.cell_size, self.cell_size, self.cell_size)
                rect = rect.inflate(-10, -10)  # margen para ver bordes
                pygame.draw.rect(game_surface, PLAYER_COLORS[cell], rect)

        # Centrar tablero en la pantalla
        game_rect = game_surface.get_rect()
        game_rect.center = screen.get_rect().center
        screen.fill(BG_COLOR)
        screen.blit(game_surface, game_rect)

        # Dibujar HUD.
        hud_surface = self.default_font.render(f"Player {self.active_player().id}", True, PLAYER_COLORS[self.active_player().id])
        screen.blit(hud_surface, (screen.get_width()/2 - hud_surface.get_width()/2, 25))