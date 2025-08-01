#Stephanie Heimbrecht, 6-27-25
#Lab 3 - this code uses the random module to use a function to calculate the product of a random numbers between b and c
import random
def randomProduct(a,b,c):
    for a in range(a):
        d=random.randrange(b,c)
    return d
        
    
def main():
    a=int(input("First integer: "))
    b=int(input("Second integer: "))
    c=int(input("Third integer (greater than the one you just entered): "))
    if b>c:
        c=int(input("Please input new third integer: "))
    answer= randomProduct(a,b,c)
    print("Your answer is", answer)
if __name__=="__main__":
    main()