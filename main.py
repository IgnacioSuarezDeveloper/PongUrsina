from ursina import Ursina, Entity, Text, held_keys, window, time, application, color, camera
from random import choice


app = Ursina(borderless=True)
window.title = "Pong"
window.borderless = True
window.fullscreen = True
window.vsync = True
window.exit_button.visible = False
window.cog_button.enabled = False
window.fps_counter.enabled = False
window.color = color.rgb32(8, 8, 20)

camera.orthographic = True
camera.fov = 10

CAMERA_WIDTH = 16
CAMERA_HEIGHT = 9

score_left = 0
score_right = 0
ball_active = True

left_paddle = Entity(
    model="quad",
    color=color.rgb32(51, 204, 255),
    scale=(0.25, 1.5),
    position=(-7, 0),
)
right_paddle = Entity(
    model="quad",
    color=color.rgb32(255, 89, 140),
    scale=(0.25, 1.5),
    position=(7, 0),
)
ball = Entity(
    model="quad",
    color=color.white,
    scale=(0.35, 0.35),
)

score_text = Text(
    text="0  -  0",
    origin=(0, 0),
    position=(0, 0.43),
    scale=2,
)
instruction_text = Text(
    text="Jugador 1: W/S    |    Jugador 2: Flechas    |    R: reiniciar",
    origin=(0, 0),
    position=(0, -0.47),
    scale=0.8,
)


def reset_ball(direction=None):
    global ball_active

    ball.position = (0, 0)
    ball_active = True
    if direction is None:
        direction = choice((-1, 1))
    reset_ball.vx = direction * 5.2
    reset_ball.vy = choice((-3.8, -2.4, 2.4, 3.8))


def update():
    global score_left, score_right

    paddle_speed = 7

    if held_keys["w"]:
        left_paddle.y += paddle_speed * time.dt
    if held_keys["s"]:
        left_paddle.y -= paddle_speed * time.dt
    if held_keys["up arrow"]:
        right_paddle.y += paddle_speed * time.dt
    if held_keys["down arrow"]:
        right_paddle.y -= paddle_speed * time.dt

    left_paddle.y = max(-3.75, min(3.75, left_paddle.y))
    right_paddle.y = max(-3.75, min(3.75, right_paddle.y))

    if held_keys["r"]:
        reset_game()

    if held_keys["escape"]:
        application.quit()

    if not ball_active:
        return

    ball.x += reset_ball.vx * time.dt
    ball.y += reset_ball.vy * time.dt

    if ball.y > 4.25:
        ball.y = 4.25
        reset_ball.vy = -abs(reset_ball.vy)
    elif ball.y < -4.25:
        ball.y = -4.25
        reset_ball.vy = abs(reset_ball.vy)

    for paddle in (left_paddle, right_paddle):
        moving_toward_paddle = (
            (paddle == left_paddle and reset_ball.vx < 0)
            or (paddle == right_paddle and reset_ball.vx > 0)
        )
        if moving_toward_paddle and abs(ball.x - paddle.x) < 0.32:
            if abs(ball.y - paddle.y) < 0.92:
                offset = (ball.y - paddle.y) / 0.75
                reset_ball.vx = abs(reset_ball.vx) if paddle == left_paddle else -abs(reset_ball.vx)
                reset_ball.vy = 5.2 * offset
                ball.x = paddle.x + 0.33 if paddle == left_paddle else paddle.x - 0.33

    if ball.x < -8.25:
        score_right += 1
        score_text.text = f"{score_left}  -  {score_right}"
        reset_ball(direction=1)
    elif ball.x > 8.25:
        score_left += 1
        score_text.text = f"{score_left}  -  {score_right}"
        reset_ball(direction=-1)


def reset_game():
    global score_left, score_right

    score_left = 0
    score_right = 0
    left_paddle.y = 0
    right_paddle.y = 0
    score_text.text = "0  -  0"
    reset_ball()


reset_ball()
app.run()
