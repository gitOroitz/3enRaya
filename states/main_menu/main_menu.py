from typing import Any
import pygame
from models import State

class MainMenu(State):
    def event(self, events: list[Any]) -> str | None:
        for event in events:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE: 
                return "game"

        return None

    
    def update(self):
        pass

    def draw(self, screen: pygame.Surface):
        title_text_surface = self.title_font.render(self.title_text, True, (255,255,255))
        action_text_surface = self.default_font.render(self.action_text, True, (255,255,255))

        screen.fill((50,50,50))
        screen.blit(title_text_surface, (screen.get_width()/2 - title_text_surface.get_width()/2, 100))
        screen.blit(action_text_surface, (screen.get_width()/2 - action_text_surface.get_width()/2, 100 + title_text_surface.get_height() + 20))
        pass

    def on_enter(self) -> None:
        self.default_font = pygame.font.Font("assets/fonts/PixelifySans-Medium.ttf", 30)

        self.title_font = pygame.font.Font("assets/fonts/PixelifySans-SemiBold.ttf", 50)
        self.title_text = "3 en raya"

        self.action_text = "Pres SPACE to start."
        return super().on_enter()
    
    def on_exit(self) -> None:
        return super().on_exit()