from settings import *

class BlockPiece:
    def __init__(self, x, y, space, size):
        self.size = size
        self.mass = 0.1
        self.moment = pymunk.moment_for_box(self.mass, (size, size))
        self.body = pymunk.Body(self.mass, self.moment)
        self.body.position = (x + size//2, y + size//2)
        self.shape = pymunk.Poly.create_box(self.body, (size, size))
        self.shape.elasticity = 0.5
        self.shape.friction = 1
        space.add(self.body, self.shape)

    def draw(self, screen):
        x, y = self.body.position
        pygame.draw.rect(screen, (40, 40, 40),
                         (x-self.size//2, y-self.size//2, self.size, self.size))

class Block:
    def __init__(self, x, y, space):
        self.mass = 5
        self.moment = pymunk.moment_for_box(self.mass, (BLOCK_SIZE, BLOCK_SIZE))
        self.body = pymunk.Body(self.mass, self.moment)
        self.body.position = (x + BLOCK_SIZE//2, y + BLOCK_SIZE//2)
        self.shape = pymunk.Poly.create_box(self.body, (BLOCK_SIZE, BLOCK_SIZE))
        self.shape.elasticity = 0.5
        self.shape.friction = 1
        self.shape.block_ref = self
        self.shape.collision_type = COLLTYPE_BLOCK
        space.add(self.body, self.shape)
        self.image = BLOCK_IMAGE
        self.space = space

    def draw(self, screen):
        x, y = self.body.position
        screen.blit(self.image, (x-BLOCK_SIZE//2, y-BLOCK_SIZE//2))

    def break_into_pieces(self, blocks):
        x, y = self.body.position
        piece_size = BLOCK_SIZE // 5
        pieces = []

        for i in range(5):
            for j in range(5):
                px = x - piece_size / 5 + i * piece_size
                py = y - piece_size / 5 + j * piece_size
                piece = BlockPiece(px, py, self.space, piece_size)
                pieces.append(piece)
        if self in blocks:
            blocks.remove(self)
        self.space.remove(self.body, self.shape)
        blocks.extend(pieces)



class SolidBlock:
    def __init__(self, x, y, space):
        self.body = pymunk.Body(body_type=pymunk.Body.STATIC)
        self.body.position = (x + BLOCK_SIZE//2, y + BLOCK_SIZE//2)
        self.shape = pymunk.Poly.create_box(self.body, (BLOCK_SIZE, BLOCK_SIZE))
        self.shape.elasticity = 0.5
        self.shape.friction = 1
        self.shape.block_ref = self
        self.shape.collision_type = COLLTYPE_SOLID
        space.add(self.body, self.shape)
        self.image = INDESTRUCTIBLE_BLOCK_IMAGE

    def draw(self, screen):
        x, y = self.body.position
        screen.blit(self.image, (x-BLOCK_SIZE//2, y-BLOCK_SIZE//2))


class ExplosiveBlock(Block):
    def __init__(self, x, y, space):
        super().__init__(x, y, space)
        self.image = TNT_IMAGE
        self.shape.collision_type = COLLTYPE_EXPLOSIVE
        self.power = 1000000
        self.explosion_radius = 150
        self.shape.block_ref = self

    def explosion(self, blocks):
        x, y = self.body.position
        for block in blocks:
            if block is self or isinstance(block, SolidBlock):
                continue
            block_x, block_y = block.body.position
            distance = math.hypot(x-block_x, y-block_y)
            if distance <= 0 or distance > self.explosion_radius:
                continue


            cos_a = (x - block_x) / distance
            sin_a = (y - block_y) / distance
            force = self.power / distance
            block.body.apply_impulse_at_local_point((cos_a*force, sin_a*force))

        if self in blocks:
            blocks.remove(self)
        self.space.remove(self.body, self.shape)

class TargetBlock(Block):
    def __init__(self, x, y, space):
        super().__init__(x, y, space)
        self.image = PIG_IMAGE
        self.shape.collision_type = COLLTYPE_TARGET