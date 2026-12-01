import random
guessesTaken = 0
print ('Hello! what is your name?')
Player = input()
print ('my name is :', Player)
number = random.randint(1, 20)
print('well, ' + Player + " I'm thinking of a number between 1 and 20")

for guessesTaken in range(6) :
    print('Take a guess')
    Guess = input()
    Guess = int(Guess)
    if Guess <= 20 :
        if Guess < number :
            print ('Your guess is low')

        if Guess > number :
            print ('Your guess is High')

        if Guess == number :
            break
    else :
        raise Exception('Number out of range')

if Guess == number:
    guessesTaken = str(guessesTaken + 1)
    print('Good job, ' + Player + '! You guessed my number in ' + guessesTaken + ' guesses!')
    
if Guess != number:
    number = str(number)
    print('Nope. The number I was thinking of was ' + number + '.')





