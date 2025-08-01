#Stephanie Heimbrecht, 7-14-25
#Lab #7 - generates a random list and finds the mean and median of the list
import random
def generateInput():
    list1=[]
    listlen=random.randint(200,500)
    len(list1)==listlen
    for i in range(listlen):
        list1.append(random.randint(1,2000))
    return list1
    
def findMean(list2):
    #CITATION- URL: https://www.techtarget.com/searchdatacenter/definition/statistical-mean-median-mode-and-range
    #CITATION- Author: TechTarget Contributor
    #CITATION- Date Written/Posted: 02-28-25
    #CITATION- Date Accessed: 7-14-25
    sumlist=0
    for i in list2:
        sumlist+=i
    average=sumlist/len(list2)
    return average
        

def findMedian(list3):
    #CITATION- URL: https://www.techtarget.com/searchdatacenter/definition/statistical-mean-median-mode-and-range
    #CITATION- Author: TechTarget Contributor
    #CITATION- Date Written/Posted: 02-28-25
    #CITATION- Date Accessed: 7-14-25
    list3.sort()
    n = len(list3)
    
    if n % 2 == 1:
        median = list3[n // 2]
    else:
        mid1 = list3[n // 2 - 1]
        mid2 = list3[n // 2]
        median = (mid1 + mid2) / 2
    return median
def main():
    list0=generateInput()
    answer1=findMean(list0)
    answer2=findMedian(list0)
    print("Mean: {0} Median: {1}".format(answer1,answer2))
    
if __name__=='__main__':
    main()