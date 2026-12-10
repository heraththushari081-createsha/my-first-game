# SNAKE GAME by Oshadha 🐍
# Python Turtle Game

import turtle
import time
import random

score = 0

# Screen
win = turtle.Screen()
win.title("Snake Game by Oshadha")
win.bgcolor("black")
win.setup(width=600, height=600)

# Snake head
head = turtle.Turtle()
head.shape("square")
head.color("green")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Food
food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.goto(100, 100)

# Score
pen = turtle.Turtle()
pen.hideturtle()
pen.color("white")
pen.penup()
pen.goto(0, 260)
pen.write("Score: 0  |  Made by Oshadha", align="center", font=("Arial", 16, "bold"))

def go_up():
    head.direction = "up"
def go_down():
    head.direction = "down"
def go_left():
    head.direction = "left"
def go_right():
    head.direction = "right"

def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    if head.direction == "down":
        head.sety(head.ycor() - 20)
    if head.direction == "left":
        head.setx(head.xcor() - 20)
    if head.direction == "right":
        head.setx(head.xcor() + 20)

win.listen()
win.onkeypress(go_up, "w")
win.onkeypress(go_down, "s")
win.onkeypress(go_left, "a")
win.onkeypress(go_right, "d")

# Game Loop
while True:
    win.update()
    move()
    time.sleep(0.1)

    # Eat food
    if head.distance(food) < 20:
        food.goto(random.randint(-250, 250), random.randint(-250, 250))
        score += 10
        pen.clear()
        pen.write(f"Score: {score}  |  Made by Oshadha", align="center", font=("Arial", 16, "bold"))
        print("Yummy! Score:", score)

    # Game Over - hit wall
    if abs(head.xcor()) > 280 or abs(head.ycor()) > 280:
        pen.clear()
        pen.goto(0, 0)
        pen.write("GAME OVER! Score: " + str(score), align="center", font=("Arial", 24, "bold"))
        time.sleep(2)
        break

print("Game Over! Final Score:", score)
