import time
from pathlib import Path
from turtle import Screen, Turtle

from food import Food
from scoreboard import Scoreboard
from snake import Snake

USERS_FILE = Path("users.txt")


def load_users():
    if not USERS_FILE.exists():
        return set()
    with open(USERS_FILE, "r", encoding="utf-8") as file:
        return {line.strip().lower() for line in file if line.strip()}


def save_user(username):
    with open(USERS_FILE, "a", encoding="utf-8") as file:
        file.write(f"{username.lower()}\n")


def show_title_ui(screen):
    title_writer = Turtle()
    title_writer.hideturtle()
    title_writer.color("white")
    title_writer.penup()
    title_writer.goto(0, 60)
    title_writer.write("Snake Game Login", align="center", font=("Arial", 28, "bold"))
    title_writer.goto(0, 20)
    title_writer.write("Enter your username in the popup", align="center", font=("Arial", 16, "normal"))
    title_writer.goto(0, -10)
    title_writer.write("New user: username will be registered", align="center", font=("Arial", 14, "normal"))
    title_writer.goto(0, -35)
    title_writer.write("Existing user: username will login", align="center", font=("Arial", 14, "normal"))
    screen.update()
    return title_writer


def login_user(screen):
    users = load_users()
    prompt_writer = show_title_ui(screen)

    while True:
        entered_name = screen.textinput("Login", "Username:")
        if entered_name is None:
            continue
        username = entered_name.strip()
        if username:
            break

    user_key = username.lower()
    if user_key not in users:
        save_user(user_key)
        message = f"Welcome {username}! Account created."
    else:
        message = f"Welcome back {username}!"

    prompt_writer.clear()
    prompt_writer.goto(0, 0)
    prompt_writer.write(message, align="center", font=("Arial", 18, "bold"))
    screen.update()
    time.sleep(1.3)
    prompt_writer.clear()
    return username


screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)

current_user = login_user(screen)

snake = Snake()
food = Food()
scoreboard = Scoreboard(current_user)

name_writer = Turtle()
name_writer.hideturtle()
name_writer.penup()
name_writer.color("white")
name_writer.goto(-285, 270)
name_writer.write(f"Player: {current_user}", align="left", font=("Arial", 12, "normal"))

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        scoreboard.increase_score()

    if (
        snake.head.xcor() > 280
        or snake.head.xcor() < -280
        or snake.head.ycor() > 280
        or snake.head.ycor() < -280
    ):
        scoreboard.reset()
        snake.reset()

    for segment in snake.segments:
        if segment == snake.head:
            continue
        if snake.head.distance(segment) < 10:
            scoreboard.reset()
            snake.reset()

screen.exitonclick()
