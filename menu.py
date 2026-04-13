from settings import *
from button import Button
import os
from game import Game

class Menu:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.level_buttons = []

        self.level_files = sorted(
            [
                f for f in os.listdir("levels") if f.startswith("level") and f.endswith(".txt")
            ], key=lambda x: int(x.replace("level", "").replace(".txt", ""))
        )

        for index, _ in enumerate(self.level_files):
            row = index // 4
            column = index % 4
            self.level_buttons.append(Button(
                column*BUTTON_WIDTH + 50, row*BUTTON_HEIGHT + 50, f"Level {index+1}"
            ))

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    for i, button in enumerate(self.level_buttons):
                        if button.hitbox.collidepoint(pygame.mouse.get_pos()):
                           Game(i+1).run()


            self.screen.blit(BG_IMAGE, (0, 0))
            for b in self.level_buttons:
                b.draw(self.screen)
            pygame.display.flip()


