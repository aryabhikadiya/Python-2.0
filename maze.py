import turtle
player = turtle.Turtle()
sc = turtle.Screen()



# maze
ref = [
    "bbbbbbbbbbbbbbbb", 
    "b             bb",
    "bbbbbb bbbb bbbb",
    "bbbbb  bbbbb  bb",
    "b      bbbbbb  b",
    "b  bbbbbb    bbb",
    "b        bbb  bb",
    "bbbbbbb     bbbb",
    "bbbbbbbbbbb    x",
    "bbbbbbbbbbbbbbbb"
]
obstactles = []
# finish = turtle.Turtle()
def maze():
    global finish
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
    if hitting(newx,newy):
        player.goto(newx,newy)
        Finish()

def Down():
    newx = player.xcor()
    newy = player.ycor()-24
    if hitting(newx,newy):
        player.goto(newx,newy)
        Finish()

def Left():
    newx = player.xcor()-24 
    newy = player.ycor()
    if hitting(newx,newy):
        player.goto(newx,newy)
        Finish()

def Right():
    newx = player.xcor()+24
    newy = player.ycor()
    if hitting(newx,newy):
        player.goto(newx,newy)
        Finish()


sc.listen()
sc.onkey(Up,"w")
sc.listen()
sc.onkey(Down,"s")
sc.listen()
sc.onkey(Left,"a")
sc.listen()
sc.onkey(Right,"d")

def hitting(x,y):
    for i in obstactles:
        if i.xcor()==x and i.ycor()==y:
            return False
    return True

def Finish():
    if player.distance(finish)<12:
        sc.bye()
        print("YOU HAVE COMPLETED THE GAME! CONGRATS!")


    

maze()
turtle.done()





