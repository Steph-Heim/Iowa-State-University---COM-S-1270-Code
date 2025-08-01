#Stephanie Heimbrecht, 8-1-25
#Lab 11 - plays the fizz Buzz game through two functions

#CITATION - URL: https://www.enjoyalgorithms.com/blog/fizz-buzz-problem
#CITATION - Author: Shubham Gautam
#CITATION - Date Written/Posted: n/a
#CITATION - Date Accessed: 8-1-25

def fizzBuzzModulus(value):
    result=[]
    for i in range(1,value+1):
        if (i%3==0) and (i%5==0):
            result.append("FizzBuzz")
        elif (i%3)==0:
            result.append("Fizz")
        elif(i%5)==0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result

def fizzBuzzDict(value):
    result= []
    fizz_buzz= {3: "Fizz", 5: "Buzz"}
    for i in range(1,value+1):
        s=""
        for key in fizz_buzz:
            if i%key==0:
                s= s+ fizz_buzz[key]
        if s=="":
            s=str(i)
        result.append(s)
    return result


def main():
    value=int(input("Value: "))
    print("Modulus result:",fizzBuzzModulus(value))
    print("Dictionary result: ", fizzBuzzDict(value))

if __name__=="__main__":
    main()