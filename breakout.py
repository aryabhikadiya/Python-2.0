import turtle

blocks = []
sc = turtle.Screen()
sc.setup(width=600,height=400)
sc.bgcolor("black")
colors = ["red","orange","yellow","green","blue"]
for r in range(5):
    for c in range(-250,300,80):
        block = turtle.Turtle()
        block.speed(100)
        block.shape("square")
        block.color(colors[r])
        block.up()
        block.goto(c,150-(r*30))
        blocks.append(block)

ball = turtle.Turtle()
ball.color("pink")
ball.shape("circle")
ball.up()
ball.goto(0,0)
ball.dx=2
ball.dy=-2


turtle.done()

        



