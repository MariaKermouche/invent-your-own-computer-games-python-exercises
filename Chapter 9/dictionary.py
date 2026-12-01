# spam = {'hello':'Hello there, how are you?', 4:'bacon', 'eggs':9999 }
# print(spam['hello'])
# print(spam[4])
# print(len(spam))

# spam = {'0':'a string', 0:'an integer'}
# print(spam[0])
# print(spam['0'])


# favorites = {'fruit':'apples', 'animal':'cats', 'number':42}
# # for k in favorites:
# #     print(k)
# for k in favorites:
#     print(favorites[k])

# favorites1 = {'fruit':'apples', 'number':42, 'animal':'cats'}
# favorites2 = {'animal':'cats', 'number':42, 'fruit':'apples'}
# print(favorites1 == favorites2)

# listFavs1 = ['apples', 'cats', 42]
# listFavs2 = ['cats', 42, 'apples']
# print(listFavs1 == listFavs2)

# favorites = {'fruit':'apples', 'animal':'cats', 'number':42}
# print(list(favorites.keys()))
# print(list(favorites.values()))

# import random
# print(random.choice(['cat', 'dog', 'mouse']))

animals = ['aardvark', 'anteater', 'antelope', 'albert']
del animals[1]
print(animals)
del animals[1]
print(animals)
del animals[1]
print(animals)
