# Stephanie Heimbrecht 6-30-2025
# Assignment #2
# This basic calculator can do 7 different operations,and even generate a lucky number! 
import random

#intro
print("Lucky Calculator!\n")
print("By: Stephanie Heimbrecht")
print("[COM S 1270 A]\n")
print("What would you like to do?\n")
option= str(input("[c]alculator, [l]ucky number, [q]uit: "))
if option=="c":
    calc= str(input("Please Choose a Calculation [+], [-], [*], [/], [//], [%], [**]:"))
    if calc=='+':
        num1= int(input("Please Enter an Integer: "))
        num2= int(input("Please Enter an Integer: "))
        answer= num1+num2
        print("The result of your calculation was:", answer)
    elif calc== '-':
        num1= int(input("Please Enter an Integer: "))
        num2= int(input("Please Enter an Integer: "))
        answer=num1-num2
        print("The result of your calculation was:", answer)
    elif calc=='*':
        num1= int(input("Please Enter an Integer: "))
        num2= int(input("Please Enter an Integer: "))
        answer=num1*num2
        print("The result of your calculation was:", answer)
    elif calc=='/':
        num1= int(input("Please Enter an Integer: "))
        num2= int(input("Please Enter an Integer: "))
        answer=num1/num2
        print("The result of your calculation was:", answer)
    elif calc=='//':
        num1= int(input("Please Enter an Integer: "))
        num2= int(input("Please Enter an Integer: "))
        if num2==0:
            print("ERROR in // Function: b = 0")
            answer=num1
        else:
            answer=num1/num2
        print("The result of your calculation was:", answer)
    elif calc=="%":
        num1= int(input("Please Enter an Integer: "))
        num2= int(input("Please Enter an Integer: "))
        answer= num1%num2
        print("The result of your calculation was:", answer)
    elif calc=='**':
        num1= int(input("Please Enter an Integer: "))
        num2= int(input("Please Enter an Integer: "))
        answer= num1**num2
        print("The result of your calculation was:", answer)
    else: 
        print("ERROR: You must enter either '+', '-', '*', '/', '//', '%', or '**'")
elif option=="l":
    num1= int(input("Please Enter an Integer: "))
    num2= int(input("Please Enter an Integer: "))
    print("Your lucky number is: ", random.randint(num1,num2))
elif option=="q":
    print("Goodbye!")
else:
    print("ERROR: I did not understand your input... Please try again...")