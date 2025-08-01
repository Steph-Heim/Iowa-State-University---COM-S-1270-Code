#Stephanie Heimbrecht, 6-27-25
#Lab 3 - this code calculates the square root of a number using the "estimation & approximation" method

#CITATION- URL: https://www.cuemath.com/algebra/square-root-of-2/
#CITATION- Author: cuemath
#CITATION- Date Written/Posted: n/a
#CITATION- Date Accessed: 6-27-25
def sqrtIter(x,iterations):
    y=(x+1)/2 #initial guess
    for iterations in range(iterations):
        y=((x/y)+y)/2
    return y
def main():
    x=int(input("What do you want to take the square root of? "))
    iterations= int(input("How many times do we want to take the square root? "))
    answer=sqrtIter(x,iterations)
    print("The answer is ", answer)

if __name__=="__main__":
    main()