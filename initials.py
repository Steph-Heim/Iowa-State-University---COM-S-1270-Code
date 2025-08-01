#Stephanie Heimbrecht, 6-23-25
#Lab 2 - this is the code that writes my initials SH

import turtle
wn= turtle.Screen()
tucker=turtle.Turtle()#tucker the turtle :)
wn.bgcolor("yellow")
#S
tucker.pensize("5")
tucker.pencolor("purple")
tucker.fillcolor("pink")
tucker.begin_fill()
for i in range(3):
    tucker.forward(25)
    tucker.left(45)
tucker.forward(30)
tucker.right(45)
tucker.forward(30)
for i in range(2):
    tucker.right(45)
    tucker.forward(25)
tucker.right(90)

tucker.right(45)
tucker.forward(25)
for k in [30, 25]:
    tucker.left(45)
    tucker.forward(k)

for i in range(2):
    tucker.right(45)
    tucker.forward(30)
tucker.right(45)
tucker.forward(40)
tucker.end_fill()

#switching between letters
tucker.up()#pick pen up
tucker.right(180)
tucker.forward(100)
tucker.right(90)
tucker.down()#place pen back down

#H
tucker.pencolor("blue")
tucker.fillcolor("green")
tucker.begin_fill()
for h in [100, 20]:
    tucker.forward(h)
    tucker.left(90)

tucker.forward(50)
for i in range(2):
    tucker.right(90)
    tucker.forward(50)

for x in [20, 100, 20, 40]:
    tucker.left(90)
    tucker.forward(x)

for y in [50, 40]:
    tucker.right(90)
    tucker.forward(y)

tucker.left(90)
tucker.forward(20)
tucker.end_fill()
wn.exitonclick()