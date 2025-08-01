#Stephanie Heimbrecht, 7-3-25
#Lab 5 - this code creates a number Diamond based off of user input

def numberDiamond(num):
    last_row = ""
    for k in range(1, num + 1):
        last_row += str(k) + " "
    max_width = len(last_row.strip())

    for i in range(1, num + 1):
        current_row = ""
        for j in range(1, i + 1):
            current_row += str(j) + " "
        current_row = current_row.strip()
        leading_spaces = (max_width - len(current_row)) // 2
        print(" " * leading_spaces + current_row)
    for i in range(num-1,0, -1):
        current_row = ""
        for j in range(1, i + 1):
            current_row += str(j) + " "
        current_row = current_row.strip()
        leading_spaces = (max_width - len(current_row)) // 2
        print(" " * leading_spaces + current_row)
                

def main():
    num=int(input("Number: "))
    numberDiamond(num)
if __name__=="__main__":
    main()