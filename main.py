import pygame
from states import MainMenu, Game
from models import State
from game_state_manager import GameStateManager


D_WIDTH, D_HEIGHT = 500, 500
FPS = 60
STATE_MAP: dict[str, type[State]] = {
    "main_menu": MainMenu,
    "game": Game
}

pygame.init()
screen = pygame.display.set_mode((D_WIDTH, D_HEIGHT))
clock = pygame.time.Clock()
gsm = GameStateManager(STATE_MAP)
gsm.change_state("main_menu")

running = True

while running:
    clock.tick(60)

    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False;
    
    gsm.handle_events(events)
    gsm.update_state()
    gsm.draw_state(screen)

    pygame.display.flip()

pygame.quit()