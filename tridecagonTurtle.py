#Stephanie Heimbrecht, 6-27-25
#Lab 3- takes user inputs & draws a regular tridecagon
import turtle
def tridecagonTurtle(s,x,y,t):
    #CITATION- URL: https://testbook.com/maths/tridecagon
    #CITATION- Author: testbook
    #CITATION- Date Written/Posted: n/a
    #CITATION- Date Accessed: 6-27-25
    t.up()
    t.goto(x,y)
    t.down()
    angle= 360/13
    for i in range(13):
        t.forward(s)
        t.right(angle)

def main():
    s=int(input("How long do you want one side of a regular tridecagon? "))
    x=int(input("Where do you want your vertex to be (x value)? "))
    y=int(input("Where do you want your vertex to be (y value)? "))
    wn= turtle.Screen()
    t= turtle.Turtle()
    tridecagonTurtle(s,x,y,t)
    wn.exitonclick()
    
if __name__=="__main__":
    main()