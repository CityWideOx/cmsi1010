"""A animation of a plane landing, controlled by the user.

The plane begins in a flying state. The user presses the down arrow key to
start descending. When the plane is close to the ground, the user must
press the up arrow key to raise the nose, otherwise the plane will crash.
After the plane touches the ground, the user presses the down arrow key
to lower the nose. Then they must press the return key to start braking.
The plane will come to a stop. At this point, the user can press the right
arrow key to start the plane again. It will accelerate on the ground until
it is going fast enough, at which point the user presses the up arrow key
to take off. The plane will then rise to a cruising altitude and fly until
the user presses the down arrow key to start descending again.

Enhancements added:
  Space     — Boost: hold to accelerate beyond cruising speed while airborne.
               Speed eases back to normal when released.
  S         — Spin: triggers a full 360-degree barrel roll while flying.
               Boost and spin are locked out during the spin.
  N         — Night mode: toggles between day and night sky colors.
  T         — Turbulence: randomly bumps the plane up and down while flying.
  H         — HUD: toggles an on-screen display of speed, altitude, and state.
  Landings  — A successful landing counter is shown in the top-right corner.
"""

import math
import random
from dataclasses import dataclass, field
import pygame

WIDTH, HEIGHT = 1024, 600
SKY_COLOR = (135, 240, 255)
NIGHT_SKY_COLOR = (10, 10, 40)
GRASS_COLOR = (128, 255, 100)
NIGHT_GRASS_COLOR = (40, 100, 40)
GRASS_HEIGHT = 100
GRASS_TOP = HEIGHT - GRASS_HEIGHT
GRASS_RECTANGLE = (0, GRASS_TOP, WIDTH, GRASS_HEIGHT)
GROUND_LEVEL = HEIGHT - (GRASS_HEIGHT // 2)
TREE_SPACING = 173
MAX_PLANE_SPEED = 23
BOOST_MAX_SPEED = 45
BOOST_ACCELERATION = 0.5
AIRBORNE_STATES = ("flying", "descending", "landing", "rising",
                   "spinning", "touching", "down")
SPIN_SPEED = 0.15        # radians per frame
CRUISING_ALTITUDE = 50
TURBULENCE_STRENGTH = 2  # max pixels of vertical bump per frame
BOOST_KEY = pygame.K_SPACE
SPIN_KEY = pygame.K_s

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Plane Landing")
clock = pygame.time.Clock()
font = pygame.font.SysFont("monospace", 20)


@dataclass
class Plane:
    x: int
    y: float
    state: str = "flying"
    speed: float = MAX_PLANE_SPEED
    rotation: float = 0.0
    color: tuple = (100, 100, 100)

    def draw(self):
        base_coords = [
            (-16, 0), (-13, 2), (-15, 7), (-12, 7), (-8, 2), (-1, 2),
            (-6, 6), (-5, 6), (8, 2), (16, 2), (19, -2), (8, -2),
            (-5, -8), (-6, -8), (-1, -2), (-13, -2)]
        rotated = base_coords if self.rotation == 0 else [
            (x * math.cos(self.rotation) - y * math.sin(self.rotation),
             x * math.sin(self.rotation) + y * math.cos(self.rotation))
            for x, y in base_coords]
        coords = [(WIDTH // 2 + 4 * x, self.y - 4 * y) for x, y in rotated]
        pygame.draw.polygon(screen, self.color, coords)

    # State descriptions:
    # "flying"     : cruising altitude, press DOWN to descend
    # "descending" : nose down, press UP to land or rise
    # "landing"    : nose raised just above ground, about to touch down
    # "touching"   : just touched ground, nose up; press DOWN to lower nose
    # "down"       : all wheels down, moving; press RETURN to brake
    # "braking"    : decelerating on ground
    # "stopped"    : fully stopped; press RIGHT to start again
    # "starting"   : accelerating on ground; press UP at full speed to take off
    # "rising"     : climbing back to cruising altitude
    # "spinning"   : mid-air barrel roll
    # "crashed"    : nose hit the ground

    def apply_boost(self, boosting):
        """Speed up while the boost key is held (airborne only).
        When released, ease back down to normal cruising speed."""
        if self.state not in AIRBORNE_STATES:
            return
        if boosting:
            self.speed = min(self.speed + BOOST_ACCELERATION, BOOST_MAX_SPEED)
        elif self.speed > MAX_PLANE_SPEED:
            self.speed = max(self.speed - BOOST_ACCELERATION, MAX_PLANE_SPEED)

    def move(self, turbulence_on):
        if self.state != "stopped":
            self.x += self.speed % TREE_SPACING

        if self.state == "flying":
            if turbulence_on:
                self.y += random.uniform(-TURBULENCE_STRENGTH, TURBULENCE_STRENGTH)
                self.y = max(10, min(CRUISING_ALTITUDE + 30, self.y))

        elif self.state == "descending":
            self.y += self.speed * 0.1
            if self.y >= GROUND_LEVEL:
                self.state = "crashed"
                self.color = (255, 0, 0)
                self.speed = 0
                self.y = GROUND_LEVEL

        elif self.state == "landing":
            self.y += self.speed * 0.1
            if self.y >= GROUND_LEVEL:
                self.state = "touching"
                self.speed = MAX_PLANE_SPEED  # reset speed on touchdown
                self.y = GROUND_LEVEL

        elif self.state == "touching":
            pass

        elif self.state == "down":
            pass

        elif self.state == "braking":
            self.speed -= 0.1
            if self.speed <= 0:
                self.speed = 0
                self.state = "stopped"

        elif self.state == "starting":
            self.y = GROUND_LEVEL
            self.speed += 0.1
            if self.speed >= MAX_PLANE_SPEED:
                self.speed = MAX_PLANE_SPEED

        elif self.state == "spinning":
            self.rotation += SPIN_SPEED
            if self.rotation >= 2 * math.pi:
                self.rotation = 0
                self.state = "flying"

        elif self.state == "rising":
            self.y -= self.speed * 0.1
            if self.y <= CRUISING_ALTITUDE:
                self.y = CRUISING_ALTITUDE
                self.state = "flying"
                self.rotation = 0


plane = Plane(0, y=float(CRUISING_ALTITUDE))
night_mode = False
turbulence_on = False
hud_on = False
landing_count = 0


def draw_tree(x, y):
    pygame.draw.rect(screen, (139, 69, 19), (x - 5, y - 20, 10, 20))
    pygame.draw.polygon(
        screen, (0, 128, 0),
        [(x - 30, y - 20), (x + 30, y - 20), (x, y - 100)])


def draw_hud():
    altitude = max(0, GROUND_LEVEL - plane.y)
    lines = [
        f"State:    {plane.state}",
        f"Speed:    {plane.speed:.1f}",
        f"Altitude: {altitude:.0f}",
    ]
    for i, line in enumerate(lines):
        surf = font.render(line, True, (255, 255, 255))
        screen.blit(surf, (10, 10 + i * 24))


def draw_scene():
    sky = NIGHT_SKY_COLOR if night_mode else SKY_COLOR
    grass = NIGHT_GRASS_COLOR if night_mode else GRASS_COLOR
    screen.fill(sky)
    pygame.draw.rect(screen, grass, GRASS_RECTANGLE)
    x = -plane.x % TREE_SPACING - TREE_SPACING
    while x < WIDTH:
        draw_tree(x, GRASS_TOP)
        x += TREE_SPACING
    plane.draw()
    plane.move(turbulence_on)

    # Landing counter (top right)
    landing_surf = font.render(f"Landings: {landing_count}", True, (255, 255, 255))
    screen.blit(landing_surf, (WIDTH - landing_surf.get_width() - 10, 10))

    if hud_on:
        draw_hud()

    # Status indicators
    indicators = []
    if turbulence_on:
        indicators.append("TURBULENCE")
    if night_mode:
        indicators.append("NIGHT")
    if plane.speed > MAX_PLANE_SPEED:
        indicators.append("BOOST")
    for i, label in enumerate(indicators):
        surf = font.render(label, True, (255, 220, 50))
        screen.blit(surf, (WIDTH // 2 - surf.get_width() // 2, 10 + i * 26))

    clock.tick(60)
    pygame.display.flip()


def main():
    global night_mode, turbulence_on, hud_on, landing_count

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.display.quit()
                raise SystemExit

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN and plane.state == "flying":
                    plane.rotation = -0.2
                    plane.state = "descending"

                elif event.key == pygame.K_UP and plane.state == "descending":
                    plane.rotation = 0.2
                    if plane.y < GROUND_LEVEL - 100:
                        plane.state = "rising"
                    else:
                        plane.state = "landing"

                elif event.key == pygame.K_DOWN and plane.state == "touching":
                    plane.rotation = 0
                    plane.state = "down"

                elif event.key == SPIN_KEY and plane.state == "flying":
                    plane.state = "spinning"

                elif event.key == pygame.K_RETURN and plane.state == "down":
                    plane.state = "braking"
                    landing_count += 1

                elif event.key == pygame.K_RIGHT and plane.state == "stopped":
                    plane.state = "starting"

                elif (event.key == pygame.K_UP and plane.state == "starting"
                      and plane.speed == MAX_PLANE_SPEED):
                    plane.rotation = 0.1
                    plane.state = "rising"

                # Enhancement: night mode toggle
                elif event.key == pygame.K_n:
                    night_mode = not night_mode

                # Enhancement: turbulence toggle
                elif event.key == pygame.K_t:
                    turbulence_on = not turbulence_on

                # Enhancement: HUD toggle
                elif event.key == pygame.K_h:
                    hud_on = not hud_on

        # Boost is locked out during a spin
        if plane.state != "spinning":
            plane.apply_boost(pygame.key.get_pressed()[BOOST_KEY])

        draw_scene()


if __name__ == "__main__":
    main()


# Enchancments:
# — Boost: hold to go beyond cruising speed while airborne; eases back when released (Space)
# — Spin: barrel roll while flying (boost locked out during spin) (s)
# — Night mode: toggles dark sky and darker grass (N)
# — Turbulence: random vertical bumps while flying to make landing harder (T)
# — HUD: on-screen display of current speed, altitude, and state (H)
# - Landing counter: counts every successful braked landing, shown top-right