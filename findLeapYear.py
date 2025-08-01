#Stephanie Heimbrecht, 7-1-25
#Lab 4 - determines if a year is a leap year

def findLeapYear(year):
    if year%4==0:
        answer=True
        if year%100==0:
            answer=False
        elif year%400==0:
            answer==True
    else:
        answer=False
    return answer
def main():
    year=int(input("Year: "))
    answer=findLeapYear(year)
    if answer==True:
        print("Yes")
    else: 
        print("No")
if __name__=="__main__":
    main()