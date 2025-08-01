#Stephanie Heimbrecht, 7-1-25
#Lab 4- takes user inputs & draws as many regular tridecagons as wanted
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
def drawMultipleTridecagons(s,x,y,nr,sr,t):
    for i in range(nr):
        n_x=x+i*sr
        tridecagonTurtle(s,n_x,y,t)
def main():
    s=int(input("How long do you want one side of a regular tridecagon? "))
    x=int(input("Where do you want your vertex to be (x value)? "))
    y=int(input("Where do you want your vertex to be (y value)? "))
    nr=int(input("How many times do you want this repeated? "))
    sr=int(input("How much space between each tridecagon? "))
    wn= turtle.Screen()
    t= turtle.Turtle()
    drawMultipleTridecagons(s,x,y,nr,sr,t)
    wn.exitonclick()
    
if __name__=="__main__":
    main()