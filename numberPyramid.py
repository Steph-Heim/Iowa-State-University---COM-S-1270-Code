#Stephanie Heimbrecht, 7-3-25
#Lab 5 - creates a number pyramid based off of user input
def numberPyramid(num):
    last_row = ""
    for k in range(1, num + 1):
        last_row += str(k) + " "
    max_width = len(last_row.strip())

    for i in range(1, num + 1):
        current_row = ""
        for j in range(1, i + 1):
            current_row+= str(j) + " "
        current_row = current_row.strip()

        leading_spaces = (max_width - len(current_row)) // 2
        print(" " * leading_spaces + current_row)
            

def main():
    num=int(input("Number: "))
    numberPyramid(num)
if __name__=="__main__":
    main()