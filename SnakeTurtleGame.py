import turtle
import time
import random

segments = []

player = turtle.Turtle()
player.shape("square")
player.color("grey")
player.penup()

wn = turtle.Screen()
wn.screensize(600,600)
wn.tracer(0)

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

def add_segment():
    segment = turtle.Turtle()
    segment.penup()
    segment.shape("square")
    segments.append(segment)

wn.onkeypress(right,"Right")
wn.onkeypress(left,"Left")
wn.onkeypress(up,"Up")
wn.onkeypress(down,"Down")
wn.listen()

add_segment()
add_segment()
add_segment()
add_segment()
add_segment()
add_segment()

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
    player.forward(20)
    for segment in segments:
        if segment.distance(player) < 19:
            game_running = False
    time.sleep(0.1)
    wn.update()
