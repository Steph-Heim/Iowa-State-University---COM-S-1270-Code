#Stephanie Heimbrecht, 6-23-25
#Lab 2 - this code calculates the annual percentage rate of a loan

#CITATION- URL: https://www.capitalone.com/learn-grow/money-management/how-to-calculate-apr-on-credit-card/
#CITATION- Author: CapitalOne
#CITATION- Date Written/Posted: 01-9-25
#CITATION- Date Accessed: 6-23-25

charge= float(input("Interest charges: "))
fee= float(input("Fees: "))
loan= float(input("Loan amount: "))
days= float(input("Number of days in the loan term: "))
apr= (((charge+fee)/loan)/days)*100

print("The annual percentage rate of your loan is:", apr)
