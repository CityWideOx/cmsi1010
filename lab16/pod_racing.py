import math
from dataclasses import dataclass
from typing import Callable
import pygame

WIDTH, HEIGHT = 1100, 600
LEFT_MARGIN = 260
RIGHT_MARGIN = 140
TOP_MARGIN = 70
LANE_GAP = 8
BACKGROUND = (20, 24, 36)
LANE_COLOR = (40, 46, 64)
TEXT_COLOR = (230, 230, 240)
POD_COLORS = [
    (255, 99, 71), (65, 180, 255), (255, 210, 60),
    (120, 220, 120), (200, 120, 255), (255, 150, 200),
]
TOTAL_TIME = 1200
DT = 10
FRAMES_PER_STEP = 6


@dataclass
class Pod:
    name: str
    velocity_at: Callable[[float], float]

    def trajectory(self, total_time, dt):
        distance = 0
        points = [(0, 0)]
        for t in range(0, total_time, dt):
            v_t = self.velocity_at(t)
            v_t_plus_dt = self.velocity_at(t + dt)
            distance += ((v_t + v_t_plus_dt) / 2) * dt
            points.append((t + dt, distance))
        return points


racers = [
    Pod("Solid Performer", lambda t: t if t < 20 else 20),
    Pod("Slow Starter", lambda t: 0 if t < 30 else min(25, (t - 30) / 2)),
    Pod("To Infinity and Beyond", lambda t: t * 0.75),
    Pod("Jerky", lambda t: 15 if (t // 10) % 2 == 0 else -5),
    Pod("Wobbler", lambda t: 15 + 10 * math.sin(t / 40)),
    Pod("Burnout", lambda t: 40 * math.exp(-t / 150) + 3),
]


def distance_at(points, step):
    """Distance at a fractional step, interpolating between computed points."""
    i = min(int(step), len(points) - 1)
    j = min(i + 1, len(points) - 1)
    fraction = step - i
    return points[i][1] + (points[j][1] - points[i][1]) * fraction


def draw_pod(screen, x, y, color):
    """Draw a pod as a little racer with a nose cone and an engine glow."""
    pygame.draw.polygon(screen, color, [(x - 34, y - 9), (x - 6, y - 9), (x + 12, y), (x - 6, y + 9), (x - 34, y + 9)])
    pygame.draw.circle(screen, (255, 170, 60), (int(x - 36), int(y)), 5)


def run_race(pods, total_time, dt):
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pod Racing")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 26)
    big_font = pygame.font.SysFont(None, 36)

    trajectories = [pod.trajectory(total_time, dt) for pod in pods]
    last_step = len(trajectories[0]) - 1
    lane_height = (HEIGHT - TOP_MARGIN - 20) // len(pods)
    track_width = WIDTH - LEFT_MARGIN - RIGHT_MARGIN
    step = 0.0
    paused = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    return
                if event.key == pygame.K_SPACE:
                    paused = not paused
                if event.key == pygame.K_r:
                    step = 0.0

        if not paused and step < last_step:
            step = min(step + 1 / FRAMES_PER_STEP, last_step)

        distances = [distance_at(points, step) for points in trajectories]
        # The track rescales so the current leader is always at the right edge.
        leader_distance = max(max(distances), 1)
        ranking = sorted(range(len(pods)), key=lambda k: distances[k], reverse=True)

        screen.fill(BACKGROUND)
        seconds = step * dt
        header = big_font.render(f"t = {seconds:6.0f} s", True, TEXT_COLOR)
        screen.blit(header, (20, 20))
        hint = font.render("Space: pause   R: restart   Esc: quit", True, (150, 150, 170))
        screen.blit(hint, (WIDTH - hint.get_width() - 20, 28))

        for k, pod in enumerate(pods):
            top = TOP_MARGIN + k * lane_height
            center_y = top + lane_height // 2
            pygame.draw.rect(screen, LANE_COLOR, (LEFT_MARGIN - 40, top + LANE_GAP // 2, track_width + 60, lane_height - LANE_GAP), border_radius=6)
            color = POD_COLORS[k % len(POD_COLORS)]
            place = ranking.index(k) + 1
            screen.blit(font.render(f"{place}. {pod.name}", True, color), (12, center_y - 9))

            fraction = max(distances[k], 0) / leader_distance
            x = LEFT_MARGIN + fraction * track_width
            draw_pod(screen, x, center_y, color)
            label = font.render(f"{distances[k]:,.0f} m", True, TEXT_COLOR)
            screen.blit(label, (WIDTH - RIGHT_MARGIN + 30, center_y - 9))

        if step >= last_step:
            winner = big_font.render(f"{pods[ranking[0]].name} wins!", True, (255, 215, 0))
            screen.blit(winner, ((WIDTH - winner.get_width()) // 2, 20))

        pygame.display.flip()
        clock.tick(60)


run_race(racers, TOTAL_TIME, DT)