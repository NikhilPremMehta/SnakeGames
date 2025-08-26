import turtle
import time
import random

game = True

window = turtle.Screen()
player = turtle.Turtle()
player.penup()
player.shape("square")
player.color("grey")
window.tracer(0)
window.screensize(400,400)
window.bgcolor("lime")
segments = []
food = turtle.Turtle()
food.shape("square")
food.color("red")
food.penup()
food.goto(random.randint(-200,200),random.randint(-200,200))



def add_segment():
    segment = turtle.Turtle()
    segment.shape("square")
    segment.penup()
    segment.setposition(player.xcor(),player.ycor())
    segments.append(segment)

def right():
    if player.heading() != 180:
        player.setheading(0)
def left():
    if player.heading() != 0:
        player.setheading(180)
def forward():
    if player.heading() != 270:
        player.setheading(90)
def backward():
    if player.heading() != 90:
        player.setheading(270)

window.onkeypress(right,"Right")
window.onkeypress(left,"Left")
window.onkeypress(forward,"Up")
window.onkeypress(backward,"Down")

window.listen()

while game:
    for i in range(len(segments)-1,0,-1):
        x = segments[i-1].xcor()
        y = segments[i-1].ycor()
        segments[i].goto(x,y)
    if len(segments) > 0:
        x = player.xcor()
        y = player.ycor()
        segments[0].goto(x,y)
    player.forward(21)
    time.sleep(0.1)
    window.update()
    for segment in segments:
        if player.distance(segment) < 20:
            segments.clear()
            game = False
    if player.distance(food) < 20:
        food.goto(random.randint(-200,200),random.randint(-200,200))
        add_segment()
    
    
