#Stephanie Heimbrecht, 7-3-25
#Lab 5 - this code creates a right triangle out of the numbers, 
#           with the greatest number being inputted by the user
def sameNumberTriangle(num):
    for i in range(1, num+1):
        for j in range(1, i+1):
            print(i,end="")
        print("")
def main():
    num=int(input("Number: "))
    sameNumberTriangle(num)

if __name__=="__main__":
    main()