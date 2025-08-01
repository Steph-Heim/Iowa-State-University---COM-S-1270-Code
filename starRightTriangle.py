#Stephanie Heimbrecht, 7-3-25
#Lab 5 - this code creates a right triangle out of stars, with size inputed by user

def starRightTriangle(num):
    for i in range(1, num+1):
        for j in range(1, i+1):
            print("*", end='')
        print("")            

def main():
    num=int(input("Number: "))
    starRightTriangle(num)

if __name__=="__main__":
    main()