import random
## 1 :
# spam = list(range(10))
# print(spam)
# random.shuffle(spam)
# print(spam)
# random.shuffle(spam)
# print(spam)

## 2 :
# spam = 42
# spam += 10 # The same as spam = spam + 10
# print(spam)
# eggs = 'Hello '
# eggs += 'world!' # The same as eggs = eggs + 'world!'
# print(eggs)

# spam = 42
# spam -= 2
# print(spam)
# spam *= 3
# print(spam)
# spam /= 10
# print(spam)

# # 3 :
# spam = ['cat', 'dog', 'bat', 'anteater']
# spam.sort()
# print(spam)
# spam = [9, 8, 3, 5.5, 5, 7, 1, 2.1, 0, 6]
# spam.sort()
# print(spam)

# # 4 :
# print(' '.join(['My', 'name', 'is', 'Zophie']))
# print( ', '.join(['Life', 'the Universe', 'and Everything']))

# 5 :
name = 'Alice'
event = 'party'
location = 'the pool'
day = 'Saturday'
time = '6:00pm'
print('Hello, ' + name + '. Will you go to the ' + event + ' at ' +
location + ' this ' + day + ' at ' + time + '?')

name = 'Alice'
event = 'party'
location = 'the pool'
day = 'Saturday'
time = '6:00pm'
print('Hello, %s. Will you go to the %s at %s this %s at %s?' % (name,
event, location, day, time))

spam = 42
print('Spam is %s' % (spam))