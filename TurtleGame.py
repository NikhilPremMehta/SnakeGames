import turtle
import random
import time

segments = []

player = turtle.Turtle()
player.shape("square")
player.color("grey")
player.penup()

window = turtle.Screen()
window.screensize(500,500)
window.tracer(0)

food = turtle.Turtle()
food.shape("square")
food.color("red")
food.penup()
food.goto(round(random.randint(-200,200)/10,1)*10,round(random.randint(-200,200)/10,1)*10)

def add_segment():
    segment = turtle.Turtle()
    segment.shape("square")
    segment.penup()
    segment.setposition(player.xcor(),player.ycor())
    segments.append(segment)
add_segment()
add_segment()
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

while True:
    for i in range(len(segments)-1, 0, -1):
        x = segments[i-1].xcor()
        y = segments[i-1].ycor()
        segments[i].goto(x,y)
    if len(segments) > 0:
        x = player.xcor()
        y = player.ycor()
        segments[0].goto(x,y)
    if player.distance(food) < 20:
        food.goto(round(random.randint(-200,200)/10)*10,round(random.randint(-200,200)/10)*10)
        add_segment()
    player.forward(20)
    time.sleep(0.1)
    window.update()
