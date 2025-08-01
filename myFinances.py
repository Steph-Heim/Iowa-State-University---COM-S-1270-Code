def annualPercentageRate(charge,fee,loan,days):
    #CITATION- URL: https://www.capitalone.com/learn-grow/money-management/how-to-calculate-apr-on-credit-card/
    #CITATION- Author: CapitalOne
    #CITATION- Date Written/Posted: 01-9-25
    #CITATION- Date Accessed: 6-23-25
    return (((charge+fee)/loan)/days)*100
def compoundAmount(princ,rate,num_comp,time):
    #CITATION- URL: https://www.investopedia.com/terms/c/compoundinterest.asp
    #CITATION- Author: Jason Fernando
    #CITATION- Date Written/Posted: 6-14-25
    #CITATION- Date Accessed: 6-23-25
    return princ*(1 + (rate/100) / num_comp)**(num_comp*time)