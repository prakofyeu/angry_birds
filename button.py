from settings import *

class Button:
    def __init__(self, x, y, text):
        self.font = pygame.font.Font(None, 30)
        self.text = self.font.render(text, True, (40, 40, 40))
        self.hitbox = pygame.Rect(x, y, BUTTON_WIDTH, BUTTON_HEIGHT)
        self.text_pos = (x+15, y+25)
        self.image = BUTTON_IMAGE

    def draw(self, screen):
        if self.hitbox.collidepoint(pygame.mouse.get_pos()):
            self.image = DARK_BUTTON_IMAGE
        else:
            self.image = BUTTON_IMAGE

        screen.blit(self.image, self.hitbox)
        screen.blit(self.text, self.text_pos)