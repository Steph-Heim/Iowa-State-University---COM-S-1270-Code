#Stephanie Heimbrecht, 7-3-25
#Lab 5 - calculates the the monthly payment on a loan, repeatedly subtracts the monthly payment from the remaining balance, & prints out table

def studentLoanAmortization(principal,yearlyInterestRate,numberOfYears):
    numberOfYears*=12
    monthlyinterestrate=yearlyInterestRate/12
    if monthlyinterestrate > 0:
        monthpay = principal * (monthlyinterestrate * (1 + monthlyinterestrate)**numberOfYears) / (((1 + monthlyinterestrate)**numberOfYears) - 1)
    else:
        monthpay = principal / numberOfYears
    print("{:<6}{:<20}{:<20}{:<20}{:<20}".format("Month", "Monthly Payment", "Interest Due", "Principal Due", "Balance"))
    remaining_principal = principal
    for i in range(1,numberOfYears+1):
        compint = remaining_principal * monthlyinterestrate
        princdue = monthpay - compint

        # Adjust last payment to account for potential floating point inaccuracies
        if i == numberOfYears:
            princdue = remaining_principal
            monthpay = princdue + compint

        remaining_principal -= princdue
        if remaining_principal < 0.005 and i == numberOfYears: # A small threshold for near zero
            remaining_principal = 0.00
        print("{:<6}{:<20}{:<20}{:<20}{:<20}".format(i, round(monthpay, 2), round(compint, 2), round(princdue, 2), round(remaining_principal, 2)))
          
def main():
    principal= float(input("Please Input the Principal: "))
    yearlyInterestRate= float(input("Please Input the Yearly Interest (input as decimal): "))
    numberOfYears= int(input("Please Input the Number of Years: "))
    studentLoanAmortization(principal,yearlyInterestRate,numberOfYears)
    
if __name__=="__main__":
    main()