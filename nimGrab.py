# Stephanie Heimbrecht,  7-7-25
# Assignment 3 -  This is the game of NIMGRAB, where you take items from an item row & avoid being the player who takes the last one!
import random
#function for turn
def playerturn(numinrow):
    loo2=True
    while(loo2==True):
        item=int(input("How many items do you want to take [1-3]?"))
        if item<1 or item>3:
            print("ERROR. Invalid choice. Choose again.")
        elif item<=numinrow:
                numinrow=numinrow-item
                print(" | " * (numinrow))
                game_over= ((numinrow) == 0)
                return numinrow, game_over
        else:
            print("Not enough items left. Try again.")
def compturn(numinrow):
    loo2=True
    while(loo2==True):
        item=random.randrange(1,4)
        if item<1 or item>3:
            print("ERROR. Invalid choice. Choose again.")
        elif item<=numinrow:
                numinrow=numinrow-item
                print(" | " * (numinrow))
                game_over= ((numinrow) == 0)
                return numinrow, game_over, item
        else:
            print("Not enough items left. Try again.")
print("NIMGrab!\n\n By: Stephanie Heimbrecht\n[COM S 1270 1]\n")#Header
#menu
loo=True
while(loo==True):
    choice1=str(input("Do you want to [p]lay, read the [r]ules, or [q]uit?"))
    if choice1=='p':
        choice2=str(input("Do you want to play against a [h]uman or [c]omputer? "))
        if choice2=='h':
            numinrow=random.randrange(20,25)#items placed in a row
            print(" | " * (numinrow+1))#print starting items
            loo3=True
            while loo3==True:
                player=1#turns
                print("Player 1's turn: ")
                numinrow, game_over= playerturn(numinrow)
                if game_over:
                    print("Player", player, "took the last item! Player 2 wins!")
                    break
                player=2
                print("Player 2's turn: ")
                numinrow, game_over= playerturn(numinrow)
                if game_over:
                    print("Player", player, "took the last item! Player 1 wins!")
                    break
                
        elif choice2=='c':
            numinrow=random.randrange(20,25)#items placed in a row
            print(" | " * (numinrow+1))#print starting items
            loo3=True
            while loo3==True:
                #turns
                print("Human's turn: ")
                numinrow, game_over= playerturn(numinrow)
                if game_over:
                    print("Human took the last item! Computer wins!")
                    break
                numinrow, game_over, item= compturn(numinrow)
                print("Computer took:", item)
                if game_over:
                    print("Computer took the last item! Human wins!")
                    break
    elif choice1=='r':
        print("The rules of this games are: you will take a number of items from a row of items,\n and you do not want to be the one who takes the last one!")
    elif choice1=='q':
        print("Goodbye!")
        loo=False