from settings import *
from game_objects import Projectile
from blocks import TargetBlock

class ProjectileManager:
    def __init__(self, space):
        self.space = space
        self.projectile = None

    def shoot(self, x, y, power, angle):
        self.projectile = Projectile(x, y, self.space)
        self.projectile.shoot(power, angle)

    def draw(self, screen):
        if self.projectile:
            self.projectile.draw(screen)

    def update(self, dt):
        if self.projectile:
            if self.projectile.update(dt):
                self.space.remove(self.projectile.body, self.projectile.shape)
                self.projectile = None


class UI:
    def __init__(self):
        self.small_font = pygame.font.Font(None, 26)
        self.big_font = pygame.font.Font(None, 34)

    def draw(self, blocks, shots, screen):
        targets = 0
        for block in blocks:
            if isinstance(block, TargetBlock):
                targets += 1

        screen.blit(
            self.small_font.render(
                f"Shots: {shots}", True, (20, 20, 20)
            ), (20, 20)
        )

        screen.blit(
            self.small_font.render(
                f"Pigs: {targets}", True, (20, 20, 20)
            ), (20, 50)
        )
