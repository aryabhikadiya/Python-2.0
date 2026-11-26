import turtle
player = turtle.Turtle()
sc = turtle.Screen()



# maze
ref = [
    "bbbbbbbbbbbbbbbb", 
    "b             bb",
    "bbbbbb bbbb bbbb",
    "bbbbb  bbbb  bb",
    "      bbbbbb  b",
    "b  bbbbbb    bbb",
    "b        bbb  bb",
    "bbbbbbb     bbbb",
    "bbbbbbbbbbb    x"
]
obstactles = []
def maze():
    for i in range(len(ref)):
        for c in range(len(ref[i])):
            character=ref[i][c]
            xpos = -288+(c*24)
            ypos = 288-(i*24)
            if character == "b":
                obstacle = turtle.Turtle()
                obstacle.speed(50)
                obstacle.shape("square")
                obstacle.color("red")
                obstacle.up()
                obstacle.goto(xpos,ypos)
                obstactles.append(obstacle)
            elif character == "x":
                finish = turtle.Turtle()
                finish.shape("circle")
                finish.color("green")
                finish.up()
                finish.goto(xpos,ypos)
# maze()
player.shape("turtle")
player.color("blue")
player.up()
player.goto(-264,264)
def Up():
    newx = player.xcor()
    newy = player.ycor()+24
    player.goto(newx,newy)


sc.listen()
sc.onkey(Up,"w")
maze()
turtle.done()





