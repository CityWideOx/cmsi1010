from dataclasses import dataclass
import math
import random
import pygame
import pygame.freetype

pygame.init()
WIDTH, HEIGHT = 1024, 768
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("K'tah")
clock = pygame.time.Clock()
font = pygame.freetype.SysFont("sans", 100)

frozen = False
UNFREEZE = pygame.USEREVENT + 1
scarecrow = None
REMOVE_SCARECROW = pygame.USEREVENT + 2


@dataclass
class Agent:
    x: int
    y: int
    radius: int
    speed: float
    color: tuple

    def draw(self):
        pygame.draw.circle(screen, self.color, (self.x, self.y), self.radius)

    def is_collided_with(self, other):
        distance = math.hypot(self.x - other.x, self.y - other.y)
        return distance < (self.radius + other.radius)


@dataclass
class Player(Agent):
    x: int = WIDTH // 2
    y: int = HEIGHT // 2
    radius: int = 20
    speed: float = 5
    color: tuple = (200, 200, 255)

    def teleport(self, pos):
        self.x, self.y = pos

    def move_towards(self, target):
        dx = target[0] - self.x
        dy = target[1] - self.y
        distance = math.hypot(dx, dy)
        if distance > 3.0:
            self.x += (dx / distance) * self.speed
            self.y += (dy / distance) * self.speed

    def is_caught_by_any_of(self, zombies):
        for zombie in zombies:
            if self.is_collided_with(zombie):
                return True
        return False


@dataclass
class Zombie(Agent):
    speed: float = 2
    radius: int = 20
    color: tuple = (80, 255, 0)
    acceleration: float = 0.0005

    def move_towards(self, target):
        self.speed += self.acceleration
        dx = target[0] - self.x
        dy = target[1] - self.y
        distance = math.hypot(dx, dy)
        if distance > 3.0:
            self.x += (dx / distance) * self.speed
            self.y += (dy / distance) * self.speed


player = Player()

zombie_types = [
    {"radius": 10,  "color": (80, 255, 0)},
    {"radius": 20,  "color": (255, 80, 0)},
    {"radius": 35,  "color": (200, 0, 255)},
    {"radius": 50,  "color": (255, 0, 80)},
    {"radius": 15,  "color": (0, 200, 255)},
    {"radius": 40,  "color": (255, 255, 0)},
    {"radius": 25,  "color": (255, 128, 0)},
    {"radius": 60,  "color": (0, 255, 180)},
]

zombies = [
    Zombie(
        x=random.randint(0, WIDTH),
        y=random.randint(0, HEIGHT),
        speed=random.uniform(0.5, 3.0),
        radius=z["radius"],
        color=z["color"]
    )
    for z in zombie_types
]


def draw_scene():
    if player.is_caught_by_any_of(zombies):
        font.render_to(screen, (20, 20), "GAME OVER", (255, 0, 0))
        pygame.display.flip()
        return

    player.move_towards(pygame.mouse.get_pos())
    for zombie in zombies:
        if not frozen:
            target = scarecrow or (player.x, player.y)
            zombie.move_towards(target)

    screen.fill((0, 100, 0))
    player.draw()
    for zombie in zombies:
        zombie.draw()
    if scarecrow is not None:
        pygame.draw.circle(screen, (255, 200, 0), scarecrow, 20)
    clock.tick(60)
    pygame.display.flip()


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        if event.type == pygame.MOUSEBUTTONDOWN:
            player.teleport(event.pos)
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_f:
                if not frozen:
                    frozen = True
                    pygame.time.set_timer(UNFREEZE, 5000, loops=1)
            elif event.key == pygame.K_s:
                if scarecrow is None:
                    scarecrow = (player.x, player.y)
                    pygame.time.set_timer(REMOVE_SCARECROW, 5000, loops=1)
        elif event.type == UNFREEZE:
            frozen = False
        elif event.type == REMOVE_SCARECROW:
            scarecrow = None
    draw_scene()