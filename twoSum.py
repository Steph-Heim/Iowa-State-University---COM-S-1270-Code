#Stephanie Heimbrecht, 8-1-25
#Lab 11 - finds the indices of the two values that add up to the target value; demonstrates through 4 functions

#CITATION - URL:https://interviewing.io/questions/two-sum
#CITATION - Author: Tom Wagner, Dominic Platt
#CITATION - Date Written/Posted: n/a
#CITATION - Date Accessed: 8-1-25
def twoSumLoops(nums, targetvalue):
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            if nums[i] + nums[j]==targetvalue:
                return [i, j]
def twoSumDict(nums, targetvalue):
    seen ={}
    for i in range (len(nums)):
        complement= targetvalue-nums[i]
    if complement in seen:
        return [seen[complement], i]
    seen[nums]=i
    return []
def twoSumLoopsAll(nums, targetvalue):
    result=[]
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
           if nums[i] + nums[j]==targetvalue:
                result.append([i,j])
    return result
def twoSumDictAll(nums, targetvalue):
    result= []
    seen={}
    for i in range (len(nums)):
        complement= targetvalue-nums[i]
    if complement in seen:
        result.append([seen[complement], i])
    seen[nums]=i
    return result
def main():
    nums= [3,5,9,18,19,4,10]
    targetvalue=7
    print("twoSumLoops result: ",twoSumLoops(nums, targetvalue))
    print("twoSumDict result: ",twoSumDict(nums, targetvalue))
    print("twoSumLoopsAll result: ",twoSumLoopsAll(nums, targetvalue))
    print("twoSumDictAll result: ",twoSumDictAll(nums, targetvalue))

if __name__=="__main__":
    main()