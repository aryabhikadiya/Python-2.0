import turtle
import random
import time
delay = 0.8
Pen = turtle.Turtle()
Sc = turtle.Screen()
Sc.bgcolor("black")
Sc.colormode(255)
Pen.speed(25)

def crcle():
    xpos = random.randint(-200,200)
    ypos = random.randint(-200,200)
    Pen.up()
    Pen.goto(xpos,ypos)
    Pen.down()
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    Pen.color((r,g,b))
    Pen.begin_fill()
    for i in range(4):
        Pen.forward(100)
        Pen.left(90)
    Pen.end_fill()
    Pen.hideturtle()

for i in range(20):
    crcle()
    time.sleep(delay)
    Pen.clear()
    delay = max(0.01,delay-0.02)

turtle.done()