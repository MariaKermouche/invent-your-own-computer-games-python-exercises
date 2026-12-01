# while True:
#     print('Press Ctrl-C to stop this infinite loop!!!')

import random
number1 = random.randint(1, 10)
number2 = random.randint(1, 10)
print('What is ' + str(number1) + ' + ' + str(number2) + '?')
answer = input()
answer = int(answer)
correctAnswer = number1 + number2
if answer == correctAnswer : 
    print('Correct!')
else :
    print('Nope! The answer is ' + str(correctAnswer))