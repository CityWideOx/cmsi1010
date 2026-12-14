import pygame
import random
import requests
from datetime import datetime

pygame.init()

WIDTH = 600
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()

# Colors
SKY_COLOR = (112, 197, 255)
BIRD_COLOR = (255, 220, 50)
PIPE_COLOR = (60, 180, 60)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 50, 50)
GROUND_COLOR = (83, 164, 73)

# Bird
bird_x = 120
bird_y = HEIGHT // 2
BIRD_RADIUS = 18
BIRD_SPEED = 4

# Pipes
pipes = []
PIPE_WIDTH = 70
PIPE_GAP = 180
PIPE_SPEED = 3
score = 0
frame = 0


def make_pipe():
    top_height = random.randint(60, HEIGHT - 220 - 60)
    return {
        "top": pygame.Rect(WIDTH, 0, PIPE_WIDTH, top_height),
        "bottom": pygame.Rect(WIDTH, top_height + PIPE_GAP, PIPE_WIDTH, HEIGHT),
        "scored": False
    }


def fetch_quote():
    try:
        response = requests.get("https://thequoteshub.com/api/", timeout=5)
        if response.status_code == 200:
            data = response.json()
            return data.get("text", "Keep going!"), data.get("author", "Unknown")
    except Exception:
        pass
    return "Keep going!", "Unknown"


def save_score(score):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("scores.txt", "a") as f:
        f.write(f"{timestamp}  score={score}\n")


def show_game_over(score):
    save_score(score)
    quote, author = fetch_quote()

    font_big = pygame.font.SysFont("sans", 56, bold=True)
    font_med = pygame.font.SysFont("sans", 32)
    font_small = pygame.font.SysFont("sans", 22)

    screen.fill(BLACK)

    title = font_big.render("GAME OVER", True, RED)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 120))

    score_text = font_med.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 210))

    # Draw the quote wrapped into lines
    words = ('"' + quote + '"').split()
    line = ""
    y = 310
    for word in words:
        test = line + " " + word if line else word
        if font_small.size(test)[0] < WIDTH - 80:
            line = test
        else:
            surf = font_small.render(line, True, (200, 200, 200))
            screen.blit(surf, (WIDTH // 2 - surf.get_width() // 2, y))
            y += 30
            line = word
    if line:
        surf = font_small.render(line, True, (200, 200, 200))
        screen.blit(surf, (WIDTH // 2 - surf.get_width() // 2, y))
        y += 30

    author_text = font_small.render("— " + author, True, (160, 160, 160))
    screen.blit(author_text, (WIDTH // 2 - author_text.get_width() // 2, y + 10))

    prompt = font_small.render("Press R to restart or Q to quit", True, WHITE)
    screen.blit(prompt, (WIDTH // 2 - prompt.get_width() // 2, HEIGHT - 100))

    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True
                if event.key == pygame.K_q:
                    return False


# Main game loop
running = True
restarting = True

while restarting:
    bird_y = HEIGHT // 2
    pipes = []
    score = 0
    frame = 0
    started = False

    font = pygame.font.SysFont("sans", 40, bold=True)
    hint_font = pygame.font.SysFont("sans", 24)

    while True:
        clock.tick(60)
        frame += 1

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                restarting = False
                break
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_UP, pygame.K_DOWN):
                    started = True
                if event.key == pygame.K_ESCAPE:
                    restarting = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            bird_y -= BIRD_SPEED
        if keys[pygame.K_DOWN]:
            bird_y += BIRD_SPEED

        bird_y = max(BIRD_RADIUS, min(HEIGHT - 60 - BIRD_RADIUS, bird_y))

        if started:
            if frame % 90 == 0:
                pipes.append(make_pipe())

            for pipe in pipes:
                pipe["top"].x -= PIPE_SPEED
                pipe["bottom"].x -= PIPE_SPEED

            pipes = [p for p in pipes if p["top"].right > 0]

            for pipe in pipes:
                if not pipe["scored"] and pipe["top"].right < bird_x:
                    pipe["scored"] = True
                    score += 1

            bird_rect = pygame.Rect(bird_x - 15, bird_y - 15, 30, 30)
            for pipe in pipes:
                if pipe["top"].colliderect(bird_rect) or pipe["bottom"].colliderect(bird_rect):
                    restarting = show_game_over(score)
                    break
            else:
                # Only keep drawing if no collision
                screen.fill(SKY_COLOR)
                for pipe in pipes:
                    pygame.draw.rect(screen, PIPE_COLOR, pipe["top"])
                    pygame.draw.rect(screen, PIPE_COLOR, pipe["bottom"])
                pygame.draw.rect(screen, GROUND_COLOR, (0, HEIGHT - 60, WIDTH, 60))
                pygame.draw.circle(screen, BIRD_COLOR, (bird_x, bird_y), BIRD_RADIUS)
                score_surf = font.render(str(score), True, WHITE)
                screen.blit(score_surf, (WIDTH // 2 - score_surf.get_width() // 2, 20))
                if not started:
                    hint = hint_font.render("Press UP / DOWN to start", True, BLACK)
                    screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, HEIGHT // 2 + 60))
                pygame.display.flip()
                continue
            break

        else:
            screen.fill(SKY_COLOR)
            pygame.draw.rect(screen, GROUND_COLOR, (0, HEIGHT - 60, WIDTH, 60))
            pygame.draw.circle(screen, BIRD_COLOR, (bird_x, bird_y), BIRD_RADIUS)
            hint = hint_font.render("Press UP / DOWN to start", True, BLACK)
            screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, HEIGHT // 2 + 60))
            pygame.display.flip()

pygame.quit()