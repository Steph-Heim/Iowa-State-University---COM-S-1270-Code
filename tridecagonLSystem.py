#Stephanie Heimbrecht, 7-9-25
#Lab 6 - draws a picture with incorporated commands and L system

# CITATION - URL: https://runestone.academy/ns/books/published/iowastateuniversity_thinkcspy_summer25/Strings/TurtlesandStringsandLSystems.html
# CITATION - Author: Brad Miller, David Ranum, Jeffrey Elkner, Peter Wentworth, Allen B. Downey, Chris Meyers, and Dario Mitchell
# CITATION - Date Written/Posted: 01-04-02
# CITATION - Date Accessed: 7-9-25
import turtle
import tridecagonTurtle
import random
def createLSystem(numIters,axiom):
    startString = axiom
    endString = ""
    for i in range(numIters):
        endString = processString(startString)
        startString = endString

    return endString

def processString(oldStr):
    newstr = ""
    for ch in oldStr:
        newstr = newstr + applyRules(ch)

    return newstr

def applyRules(ch):
    newstr = ""
    if ch == 'F':
        newstr = 'F-F++F-F'   # Rule 1
    elif ch=='B':
        newstr= 'P+ F-B++H'# Rule 2
    else:
        newstr = ch    # no rules apply so keep the character

    return newstr

def drawLsystem(aTurtle, instructions, angle, distance):
    for cmd in instructions:
        if cmd == 'F':
            aTurtle.forward(distance)
        elif cmd == 'B':
            aTurtle.backward(distance)
        elif cmd=='P':
            x=random.randint(-300,300)
            y=random.randint(-300,300)
            aTurtle.penup()
            aTurtle.goto(x,y)
            aTurtle.pendown()
        elif cmd=='H':
            s=random.randint(0,30)
            tridecagonTurtle.tridecagonTurtle(s, x,y, aTurtle)
        elif cmd == '+':
            aTurtle.right(angle)
        elif cmd == '-':
            aTurtle.left(angle)
        

def main():
    list=['F', 'B']
    chosen=random.choice(list)
    inst = createLSystem(4,chosen)   # create the string
    print(inst)
    t = turtle.Turtle()            # create the turtle
    wn = turtle.Screen()

    t.up()
    t.back(200)
    t.down()
    t.speed(9)
    drawLsystem(t, inst, 60, 5)   # draw the picture
                                  # angle 60, segment length 5
    wn.exitonclick()

main()
