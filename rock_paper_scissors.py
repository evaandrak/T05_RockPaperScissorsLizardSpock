import random

def emojis(PlayerChoice):
    if PlayerChoice == 1:
        return '✊'
    if PlayerChoice == 2:
        return '✋'
    if PlayerChoice == 3:
        return '✌️'

def WhoWins(player, computer):
    if player == 1 and computer == 1:
        return  " no one wins"
    if player == 1 and computer == 2:
        return  " computer wins"
    if player == 1 and computer == 3:
        return  " player wins "
    if player == 2 and computer == 1:
        return " player wins"
    if player == 2 and computer == 2:
        return  " no one wins"
    if player == 2 and computer == 3:
        return  " computer wins"
    if player == 3 and computer == 1:
        return  " computer wins"
    if player == 3 and computer == 2:
        return  " player wins"
    if player == 3 and computer == 3:
        return  " no one wins"


player = 1
computer = 1

print(' ===================')
print(' Rock Paper Scissors')
print(' ===================')
print('')
print('1) ✊')
print('2) ✋')
print('3) ✌️')
print('')

playeranwser = input('Pick a number: ')

player = int(playeranwser)
computer =  random.randint(1,3)

print ('You Chose'+ emojis(player))
print('computer Chose'+ emojis(player))

print(WhoWins(player,computer))
