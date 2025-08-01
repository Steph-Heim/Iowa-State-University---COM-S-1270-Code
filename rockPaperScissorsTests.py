#Stephanie Heimbrecht, 7-21-25
#lab 9 - unit tests for rockPaperScissors code

from rockPaperScissors import(generateComputerMove, determineWinner, playRound)

def test_computermove():
    assert generateComputerMove()=='Rock' or 'Paper' or 'Scissors'

def test_determinewinner():
    assert determineWinner('Rock', 'Paper')=='Paper'
    assert determineWinner('Paper', 'Rock')=='Rock'
    assert determineWinner('Paper', 'Paper')=='Draw'

def test_playround():
    assert playRound('Rock', 'Paper')=='Computer Wins!'
    assert playRound('Paper', 'Rock')=='You win'
    assert playRound('Paper','Paper')=='Draw'