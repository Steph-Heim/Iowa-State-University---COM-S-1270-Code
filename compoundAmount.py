#Stephanie Heimbrecht, 6-23-25
#Lab 2 - this code calculates compound interest

#CITATION- URL: https://www.investopedia.com/terms/c/compoundinterest.asp
#CITATION- Author: Jason Fernando
#CITATION- Date Written/Posted: 6-14-25
#CITATION- Date Accessed: 6-23-25

princ= float(input("Principal amt: "))
rate= float(input("Interest rate (as percentage): "))
num_comp= float(input("Number of times the interest compounds in a year: "))
time=float(input("Time (years): "))

accrued_amt= princ*(1 + (rate/100) / num_comp)**(num_comp*time)
print("The compound interest is", accrued_amt)