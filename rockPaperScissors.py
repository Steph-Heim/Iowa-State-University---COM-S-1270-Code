#Stephanie Heimbrecht, 7-21-25
#Lab #9 - code for a game of rock, paper, scissors

import random
def generateComputerMove():
    choices=['Rock', 'Paper', 'Scissors']
    chosen=random.choice(choices)
    return chosen
def determineWinner(humanChoice, computerChoice):
    if (humanChoice=='Rock' and computerChoice=='Paper') or (humanChoice=='Rock' and computerChoice=='Paper'):
        winner='Paper'
    elif (humanChoice=='Rock' and computerChoice=='Scissors') or (computerChoice=='Rock' and humanChoice=='Scissors'):
        winner='Rock'
    elif (humanChoice=='Paper' and computerChoice=='Scissors') or (computerChoice=='Paper' and humanChoice=='Scissors'):
        winner='Scissors'
    elif (humanChoice=='Rock' and computerChoice=='Paper') or (computerChoice=='Rock' and humanChoice=='Paper'):
        winner='Paper'
    else:
        winner='Draw'
    return winner
        
def playRound(human):
    computer=generateComputerMove()
    result=determineWinner(human, computer)
    if human==result:
        phrase= 'You win!'
    else:
        phrase= 'Computer wins!'
    return phrase
def main():
    humanscore=0.0
    compscore=0.0
    loop=True
    while(loop):
        rounds=int(input("How many rounds (make sure it is an odd number)? "))
        if rounds%2!=0:
            loop=False
    for i in range(rounds):
        humanChoice=str(input("Rock, Paper, or Scissors? "))
        result=playRound(humanChoice)
        if result=='You win':
            humanscore+=1
        else:
            compscore+=1
        print(result)
    humanscore= humanscore/rounds
    compscore= compscore/rounds
    if humanscore>compscore:
        print("You win!")
    elif compscore>humanscore:
        print("Computer won!")
    else:
        print('Draw!')

if __name__=="__main__":
    main()