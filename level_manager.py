from blocks import *
from settings import *

class LevelManager:
    def __init__(self, level, space):
        self.space = space
        self.create_floor()
        self.blocks = []
        self.load_blocks(level)

        self.space.on_collision(COLLTYPE_PROJECTILE, COLLTYPE_BLOCK, post_solve=self.projectile_hits_block)
        self.space.on_collision(COLLTYPE_PROJECTILE, COLLTYPE_EXPLOSIVE, post_solve=self.projectile_hits_explosive)

    def load_blocks(self, level):
        filename = f"levels/level{level}.txt"
        with open(filename, "r") as file:
            for line_number, line in enumerate(file):
                for symbol_number, symbol in enumerate(line):
                    x = symbol_number * BLOCK_SIZE
                    y = line_number * BLOCK_SIZE
                    if symbol == "#":
                        self.blocks.append(Block(x, y, self.space))
                    if symbol == "@":
                        self.blocks.append(SolidBlock(x, y, self.space))
                    if symbol == "E":
                        self.blocks.append(ExplosiveBlock(x, y, self.space))
                    if symbol == "*":
                        self.blocks.append(TargetBlock(x, y, self.space))

    def draw(self, screen):
        for b in self.blocks:
            b.draw(screen)


    def create_floor(self):
        body = pymunk.Body(body_type=pymunk.Body.STATIC)

        floor = pymunk.Segment(body, (0, GROUND_Y), (SCREEN_WIDTH, GROUND_Y), 5)
        floor.elasticity = 0.5
        floor.friction = 1

        ceiling = pymunk.Segment(body, (0, 0), (SCREEN_WIDTH, 0), 5)
        ceiling.elasticity = 0.5
        ceiling.friction = 1

        left_wall = pymunk.Segment(body, (0, 0), (0, GROUND_Y), 5)
        left_wall.elasticity = 0.5
        left_wall.friction = 1

        right_wall = pymunk.Segment(body, (SCREEN_WIDTH, 0), (SCREEN_WIDTH, GROUND_Y), 5)
        right_wall.elasticity = 0.5
        right_wall.friction = 1

        self.space.add(body, left_wall, right_wall, ceiling, floor)

    def delete_block(self, block):
        if block in self.blocks:
            self.space.remove(block.body, block.shape)
            self.blocks.remove(block)

    def projectile_hits_block(self, arbiter, space, data):
        impulse = arbiter.total_impulse.length
        for shape in arbiter.shapes:
            block = getattr(shape, "block_ref", None)
            if block and impulse > 500:
                block.break_into_pieces(self.blocks)
                self.delete_block(block)

        return True

    def explode_block(self, block):
        if block in self.blocks:
            block.explosion(self.blocks)
            self.delete_block(block)

    def projectile_hits_explosive(self, arbiter, space, data):
        impulse = arbiter.total_impulse.length
        for shape in arbiter.shapes:
            block = getattr(shape, "block_ref", None)
            if block and impulse > 500:
                self.explode_block(block)
        return True
