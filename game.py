from settings import *
from systems import *
from game_objects import Slingshot, Trajectory
from level_manager import LevelManager

class Game:
    def __init__(self, level):
        self.level = level
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()

        self.space = pymunk.Space()
        self.space.gravity = (0, GRAVITY)
        self.level_manager = LevelManager(level, self.space)

        self.slingshot = Slingshot(100, GROUND_Y-50)
        self.projectile_manager = ProjectileManager(self.space)
        self.shots = 5
        self.ui = UI()

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()

            dt = self.clock.tick(60) / 1000
            self.space.step(dt)

            shot = self.slingshot.handle_input()
            if shot and self.shots > 0:
                self.shots -= 1
                power, angle = shot
                self.projectile_manager.shoot(self.slingshot.x, self.slingshot.y, power, angle)

            self.projectile_manager.update(dt)
            self.screen.blit(BG_IMAGE, (0, 0))
            self.slingshot.draw(self.screen)
            self.projectile_manager.draw(self.screen)
            self.level_manager.draw(self.screen)

            if self.slingshot.holding:
                Trajectory.draw(
                    self.screen, (self.slingshot.x, self.slingshot.y),
                    self.slingshot.power, self.slingshot.angle, 5
                )
            self.ui.draw(self.level_manager.blocks, self.shots, self.screen)
            pygame.display.flip()

