from settings import *

class Projectile:
    def __init__(self, x, y , space):
        self.mass = 5
        self.moment = pymunk.moment_for_circle(self.mass, 0, PROJECTILE_RADIUS)
        self.body = pymunk.Body(self.mass, self.moment)
        self.body.position = (x, y)
        self.shape = pymunk.Circle(self.body, PROJECTILE_RADIUS)
        self.shape.elasticity = 0.5
        self.shape.friction = 0.5
        self.shape.collision_type = COLLTYPE_PROJECTILE
        space.add(self.body, self.shape)
        self.lifetime = 5
        self.time_alive = 0

    def update(self, dt):
        self.time_alive += dt
        return self.time_alive >= self.lifetime

    def shoot(self, power, angle):
        impulse = (power*math.cos(angle), power*math.sin(angle))
        self.body.apply_impulse_at_local_point(impulse)

    def draw(self, screen):
        x, y = self.body.position
        screen.blit(BIRD_IMAGE, (x-PROJECTILE_RADIUS, y-PROJECTILE_RADIUS))


class Slingshot:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.angle = 0
        self.power = 0
        self.holding = False
        self.hold_time = 0

    def handle_input(self):
        mx, my = pygame.mouse.get_pos()
        if pygame.mouse.get_pressed()[0]:
            if not self.holding:
                self.holding = True
                self.hold_time = pygame.time.get_ticks()
            self.angle = math.atan2(self.y - my, self.x - mx)
            self.power = min(pygame.time.get_ticks()-self.hold_time, 5000)
        else:
            if self.holding:
                self.holding = False
                final_power, final_angle = self.power, self.angle
                self.power = 0
                self.angle = 0
                return final_power, final_angle

    def draw(self, screen):
        screen.blit(SLINGSHOT_IMAGE, (self.x-50, self.y-10))
        if self.holding:
            pygame.draw.line(screen,
                             (0, 200, 0), (self.x, self.y),
                             pygame.mouse.get_pos(), 5
                             )


class Trajectory:
    @staticmethod
    def draw(screen, start_pos, power, angle, mass):
        points = []
        g = GRAVITY
        vx0 = (power*math.cos(angle))/mass
        vy0 = (power*math.sin(angle))/mass

        for i in range(0, 100):
            t = i*0.05
            px = start_pos[0] + vx0*t
            py = start_pos[1] + vy0*t + (g*t*t)/2

            if py >= SCREEN_HEIGHT:
                break

            points.append((px, py))

        for x, y in points:
            pygame.draw.circle(screen, (0, 200, 0), (int(x), int(y)), 2)

