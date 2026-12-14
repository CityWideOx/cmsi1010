import pygame
from dataclasses import dataclass

WIDTH, HEIGHT = 800, 600
SKY_COLOR = (0, 0, 0)
SUN_COLOR = (220, 220, 220)
SUN_POSITION = (WIDTH - 100, 100)
SUN_RADIUS = 150
GRASS_COLOR = (0, 128, 0)
GRASS_HEIGHT = 100
GRASS_TOP = HEIGHT - GRASS_HEIGHT
GRASS_RECTANGLE = (0, GRASS_TOP, WIDTH, GRASS_HEIGHT)
clock = pygame.time.Clock()


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Alien Invasion")

@dataclass
class UFO:
    x: int
    y: int
    width: int = 100
    height: int = 30
    color: tuple = (128, 128, 128)
    speed: int = 1

    def move(self):
        self.x += 1
        if self.x > WIDTH:
            self.x = -self.width

    def draw(self):
        pygame.draw.ellipse(
            screen, self.color, (self.x, self.y, self.width, self.height))
        pygame.draw.ellipse(
            screen, self.color,
            (self.x + self.width//4, self.y-self.height//3, self.width//2, self.height))

ufos = [
    UFO(x=0,   y=50),
    UFO(x=200, y=100, width=80,  height=20),
    UFO(x=400, y=150, width=120),
    UFO(x=600, y=200),
    UFO(x=100, y=250, width=90,  height=25, speed=2),
    UFO(x=300, y=80,  width=70,  height=15, speed=3),
    UFO(x=500, y=300, width=110, height=35, speed=1),
    UFO(x=50,  y=350, width=60,  height=20, speed=2),
    UFO(x=700, y=130, width=130, height=40, speed=1),
    UFO(x=250, y=400, width=85,  height=22, speed=3),
    UFO(x=450, y=180, width=95,  height=28, speed=2),
    UFO(x=650, y=320, width=75,  height=18, speed=4),
    UFO(x=150, y=420, width=105, height=32, speed=1),
    UFO(x=550, y=70,  width=65,  height=16, speed=3),
    UFO(x=350, y=460, width=115, height=38, speed=2),
]
        
def draw_scene():
    screen.fill(SKY_COLOR)
    pygame.draw.circle(screen, SUN_COLOR, SUN_POSITION, SUN_RADIUS)
    pygame.draw.rect(screen, GRASS_COLOR, GRASS_RECTANGLE)
    for ufo in ufos:
        ufo.draw()
        ufo.move()
    clock.tick(1200000000)

    pygame.display.flip()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.display.quit()
            raise SystemExit
    draw_scene()

