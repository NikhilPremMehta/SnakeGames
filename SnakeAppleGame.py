
import turtle
import time
import random

delay = 0.1
score = 0

segments = []
color = ["red","orange","yellow","green","blue","indigo","violet"]

window = turtle.Screen() 
window.setup(651,651)
window.tracer(0)
window.bgcolor("lime")

player = turtle.Turtle()
player.penup()
player.shape("square")
player.turtlesize(1)
player.color("grey")

food = turtle.Turtle()
food.shape("square")
food.color("orange")
food.penup()
food.goto(random.randint(-14,14)*21,random.randint(-14,14)*21)

score_board = turtle.Turtle()
score_board.penup()
score_board.goto(200,250)
score_board.hideturtle()
score_board.write(f"Score: {score}")


def add_segment():
    segment = turtle.Turtle()
    segment.shape("square")
    segment.color(color[score%7])
    segment.penup()
    segment.goto(player.xcor(),player.ycor())
    segments.append(segment)

def right():
    if player.heading() != 180:
        player.setheading(0)
def left():
    if player.heading() != 0:
        player.setheading(180)

def up():
    if player.heading() != 270:
        player.setheading(90)
        
def down():
    if player.heading() != 90:
        player.setheading(270)
        
window.onkeypress(right,"Right")
window.onkeypress(left,"Left")
window.onkeypress(up,"Up")
window.onkeypress(down,"Down")
window.listen()

for i in range(1):
    add_segment()
    if delay > 0.002:
        delay -= 0.002

game_running = True

while game_running:
    for i in range(len(segments)-1,0,-1):
        x = segments[i-1].xcor()
        y = segments[i-1].ycor()
        segments[i].goto(x,y)
    if len(segments) > 0:
        x = player.xcor()
        y = player.ycor()
        segments[0].goto(x,y)
    player.forward(21)
    time.sleep(delay)
    window.update()
    for segment in segments:
        if segment.distance(player) < 19:
            game_running = False
    if player.distance(food) < 19:
        food.goto(random.randint(-15,15)*21,random.randint(-15,15)*21)
        food.color(color[(score+2)%7])
        if delay > 0.002:
            delay -= 0.002
        score += 1
        add_segment()
    if abs(player.xcor()) > 315:
        game_running = False
    if abs(player.ycor()) > 315:
        game_running = False
    score_board.clear()
    score_board.write(f"Score: {score}",font = ('Arial',18,'normal'))




        
