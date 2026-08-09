import pygame
import random
import os
import math
from array import array

pygame.init()

# ================= SCREEN =================

WIDTH = 700
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

# ================= SETTINGS =================

CELL = 20
FPS = 6

TOP = 50
BOTTOM = 500

# ================= COLORS =================

BG = (8, 25, 20)
GRID = (12, 45, 32)

GREEN = (50, 220, 80)
LIGHT_GREEN = (130, 255, 130)

RED = (255, 60, 60)
WHITE = (255, 255, 255)
YELLOW = (255, 220, 60)

BUTTON = (45, 110, 70)
BUTTON_BORDER = (90, 200, 120)

DARK = (10, 10, 10)

# ================= FONT =================

font = pygame.font.Font(None, 28)
big_font = pygame.font.Font(None, 55)


# =================================================
# SOUND
# =================================================

eat_sound = None

try:
    pygame.mixer.init()

    sample_rate = 44100
    duration = 0.10
    frequency = 750

    sound_data = array("h")

    for i in range(int(sample_rate * duration)):

        value = int(
            9000 *
            math.sin(
                2 * math.pi *
                frequency *
                i /
                sample_rate
            )
        )

        sound_data.append(value)

    eat_sound = pygame.mixer.Sound(
        buffer=sound_data
    )

    eat_sound.set_volume(0.5)

except:
    eat_sound = None


# =================================================
# HIGH SCORE
# =================================================

high_score = 0

try:

    if os.path.exists("highscore.txt"):

        with open(
            "highscore.txt",
            "r"
        ) as f:

            high_score = int(f.read())

except:

    high_score = 0


# =================================================
# BACKGROUND
# =================================================

def draw_background():

    screen.fill(BG)

    for x in range(
        0,
        WIDTH,
        CELL
    ):

        pygame.draw.line(
            screen,
            GRID,
            (x, TOP),
            (x, BOTTOM)
        )

    for y in range(
        TOP,
        BOTTOM,
        CELL
    ):

        pygame.draw.line(
            screen,
            GRID,
            (0, y),
            (WIDTH, y)
        )

    pygame.draw.rect(
        screen,
        GREEN,
        (
            0,
            TOP,
            WIDTH,
            BOTTOM - TOP
        ),
        3
    )


# =================================================
# FOOD
# =================================================

def make_food(snake):

    while True:

        x = random.randrange(
            1,
            (WIDTH // CELL) - 1
        ) * CELL

        y = random.randrange(
            3,
            BOTTOM // CELL
        ) * CELL

        if y < TOP:
            continue

        if [x, y] in snake:
            continue

        return [x, y]


# =================================================
# RESET
# =================================================

def reset_game():

    snake = [
        [300, 200],
        [280, 200],
        [260, 200]
    ]

    direction = "RIGHT"
    next_direction = "RIGHT"

    food = make_food(snake)

    score = 0
    paused = False
    game_over = False

    return (
        snake,
        direction,
        next_direction,
        food,
        score,
        paused,
        game_over
    )


(
    snake,
    direction,
    next_direction,
    food,
    score,
    paused,
    game_over
) = reset_game()


# =================================================
# BUTTONS
# =================================================

pause_button = pygame.Rect(
    490,
    8,
    95,
    35
)

up_button = pygame.Rect(
    270,
    570,
    60,
    40
)

left_button = pygame.Rect(
    200,
    625,
    60,
    40
)

down_button = pygame.Rect(
    270,
    625,
    60,
    40
)

right_button = pygame.Rect(
    340,
    625,
    60,
    40
)


# =================================================
# BUTTON
# =================================================

def draw_button(rect):

    pygame.draw.rect(
        screen,
        BUTTON,
        rect,
        border_radius=10
    )

    pygame.draw.rect(
        screen,
        BUTTON_BORDER,
        rect,
        2,
        border_radius=10
    )


# =================================================
# ARROWS
# =================================================

def draw_arrow(
    rect,
    direction
):

    draw_button(rect)

    cx = rect.centerx
    cy = rect.centery

    size = 13

    if direction == "UP":

        points = [
            (cx, cy - size),
            (cx - size, cy + size),
            (cx + size, cy + size)
        ]

    elif direction == "DOWN":

        points = [
            (cx, cy + size),
            (cx - size, cy - size),
            (cx + size, cy - size)
        ]

    elif direction == "LEFT":

        points = [
            (cx - size, cy),
            (cx + size, cy - size),
            (cx + size, cy + size)
        ]

    else:

        points = [
            (cx + size, cy),
            (cx - size, cy - size),
            (cx - size, cy + size)
        ]

    pygame.draw.polygon(
        screen,
        WHITE,
        points
    )


# =================================================
# MAIN LOOP
# =================================================

running = True

while running:

    # =================================================
    # EVENTS
    # =================================================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False


        # ---------------- KEYBOARD ----------------

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP:

                if direction != "DOWN":
                    next_direction = "UP"

            elif event.key == pygame.K_DOWN:

                if direction != "UP":
                    next_direction = "DOWN"

            elif event.key == pygame.K_LEFT:

                if direction != "RIGHT":
                    next_direction = "LEFT"

            elif event.key == pygame.K_RIGHT:

                if direction != "LEFT":
                    next_direction = "RIGHT"

            elif event.key == pygame.K_SPACE:

                if not game_over:

                    paused = not paused


        # ---------------- TOUCH ----------------

        if event.type == pygame.MOUSEBUTTONDOWN:

            x, y = event.pos


            if pause_button.collidepoint(
                x,
                y
            ):

                if not game_over:

                    paused = not paused


            elif up_button.collidepoint(
                x,
                y
            ):

                if direction != "DOWN":

                    next_direction = "UP"


            elif down_button.collidepoint(
                x,
                y
            ):

                if direction != "UP":

                    next_direction = "DOWN"


            elif left_button.collidepoint(
                x,
                y
            ):

                if direction != "RIGHT":

                    next_direction = "LEFT"


            elif right_button.collidepoint(
                x,
                y
            ):

                if direction != "LEFT":

                    next_direction = "RIGHT"


            elif game_over:

                (
                    snake,
                    direction,
                    next_direction,
                    food,
                    score,
                    paused,
                    game_over
                ) = reset_game()


    # =================================================
    # UPDATE GAME
    # =================================================

    if not paused and not game_over:

        direction = next_direction

        x = snake[0][0]
        y = snake[0][1]


        if direction == "UP":

            y -= CELL

        elif direction == "DOWN":

            y += CELL

        elif direction == "LEFT":

            x -= CELL

        elif direction == "RIGHT":

            x += CELL


        new_head = [x, y]


        # WALL
        if (
            x < 0
            or x >= WIDTH
            or y < TOP
            or y >= BOTTOM
        ):

            game_over = True


        # BODY
        elif new_head in snake:

            game_over = True


        else:

            snake.insert(
                0,
                new_head
            )


            # =================================================
            # FOOD EATEN
            # =================================================

            if new_head == food:

                score += 1

                # SOUND
                if eat_sound is not None:

                    eat_sound.play()

                food = make_food(
                    snake
                )


                # HIGH SCORE
                if score > high_score:

                    high_score = score

                    try:

                        with open(
                            "highscore.txt",
                            "w"
                        ) as f:

                            f.write(
                                str(high_score)
                            )

                    except:

                        pass

            else:

                snake.pop()


    # =================================================
    # DRAW BACKGROUND
    # =================================================

    draw_background()


    # =================================================
    # SCORE
    # =================================================

    score_text = font.render(
        "Score: " + str(score),
        True,
        WHITE
    )

    high_text = font.render(
        "High: " + str(high_score),
        True,
        YELLOW
    )

    screen.blit(
        score_text,
        (10, 15)
    )

    screen.blit(
        high_text,
        (130, 15)
    )


    # =================================================
    # PAUSE
    # =================================================

    draw_button(
        pause_button
    )

    pause_text = font.render(
        "PLAY" if paused else "PAUSE",
        True,
        WHITE
    )

    screen.blit(
        pause_text,
        (
            pause_button.centerx -
            pause_text.get_width() // 2,

            pause_button.centery -
            pause_text.get_height() // 2
        )
    )


    # =================================================
    # FOOD
    # =================================================

    pygame.draw.circle(
        screen,
        RED,
        (
            food[0] + 10,
            food[1] + 10
        ),
        8
    )

    pygame.draw.circle(
        screen,
        WHITE,
        (
            food[0] + 7,
            food[1] + 6
        ),
        2
    )


    # =================================================
    # SNAKE
    # =================================================

    for i, part in enumerate(snake):

        x = part[0]
        y = part[1]


        if i == 0:

            color = LIGHT_GREEN

        else:

            color = GREEN


        # Main body
        pygame.draw.rect(
            screen,
            color,
            (
                x + 2,
                y + 2,
                16,
                16
            ),
            border_radius=5
        )


        # Head eyes
        if i == 0:

            if direction == "RIGHT":

                eye1 = (
                    x + 14,
                    y + 6
                )

                eye2 = (
                    x + 14,
                    y + 14
                )

            elif direction == "LEFT":

                eye1 = (
                    x + 6,
                    y + 6
                )

                eye2 = (
                    x + 6,
                    y + 14
                )

            elif direction == "UP":

                eye1 = (
                    x + 6,
                    y + 6
                )

                eye2 = (
                    x + 14,
                    y + 6
                )

            else:

                eye1 = (
                    x + 6,
                    y + 14
                )

                eye2 = (
                    x + 14,
                    y + 14
                )


            pygame.draw.circle(
                screen,
                DARK,
                eye1,
                2
            )

            pygame.draw.circle(
                screen,
                DARK,
                eye2,
                2
            )


    # =================================================
    # ARROW BUTTONS
    # =================================================

    draw_arrow(
        up_button,
        "UP"
    )

    draw_arrow(
        left_button,
        "LEFT"
    )

    draw_arrow(
        down_button,
        "DOWN"
    )

    draw_arrow(
        right_button,
        "RIGHT"
    )


    # =================================================
    # PAUSED
    # =================================================

    if paused and not game_over:

        overlay = pygame.Surface(
            (WIDTH, HEIGHT)
        )

        overlay.set_alpha(170)

        overlay.fill(DARK)

        screen.blit(
            overlay,
            (0, 0)
        )

        text = big_font.render(
            "PAUSED",
            True,
            WHITE
        )

        screen.blit(
            text,
            (
                WIDTH // 2 -
                text.get_width() // 2,
                200
            )
        )


    # =================================================
    # GAME OVER
    # =================================================

    if game_over:

        overlay = pygame.Surface(
            (WIDTH, HEIGHT)
        )

        overlay.set_alpha(180)

        overlay.fill(DARK)

        screen.blit(
            overlay,
            (0, 0)
        )

        text = big_font.render(
            "GAME OVER",
            True,
            RED
        )

        screen.blit(
            text,
            (
                WIDTH // 2 -
                text.get_width() // 2,
                200
            )
        )

        score_over = font.render(
            "Score: " + str(score),
            True,
            WHITE
        )

        screen.blit(
            score_over,
            (
                WIDTH // 2 -
                score_over.get_width() // 2,
                265
            )
        )

        restart = font.render(
            "Tap screen to restart",
            True,
            YELLOW
        )

        screen.blit(
            restart,
            (
                WIDTH // 2 -
                restart.get_width() // 2,
                305
            )
        )


    # =================================================
    # UPDATE
    # =================================================

    pygame.display.update()

    clock.tick(FPS)


pygame.quit()