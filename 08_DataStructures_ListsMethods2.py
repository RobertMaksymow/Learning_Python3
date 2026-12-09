# SLICING

letters = ["a", "b", "c", "d", "e", "f", "g"]
sliced_list = letters[1:6]
print(sliced_list)
# ["b", "c", "d", "e", "f"]

suitcase = ["shirt", "shirt", "pants", "pants", "pajamas", "books"]

beginning = suitcase[0:2]
print(beginning)
# ['shirt', 'shirt']

middle = suitcase[2:4]
print(middle)
# ['pants', 'pants']

fruits = ["apple", "cherry", "pineapple", "orange", "mango"]
print(fruits[:3])
# ['apple', 'cherry', 'pineapple']

print(fruits[-2:])
# ['orange', 'mango']

print(fruits[:-3])
# ['apple', 'cherry']

# Counting in a List
votes = ["Jake", "Jake", "Laurie", "Laurie", "Laurie", "Jake", "Jake", "Jake", "Laurie", "Cassie", "Cassie", "Jake", "Jake", "Cassie", "Laurie", "Cassie", "Jake", "Jake", "Cassie", "Laurie"]

jake_votes = votes.count('Jake')
print(jake_votes)

# SORTING Lists
names = ["Xander", "Buffy", "Angel", "Willow", "Giles"]
names.sort()
print(names)
#['Angel', 'Buffy', 'Giles', 'Willow', 'Xander']

names.sort(reverse=True)
print(names)
# ['Xander', 'Willow', 'Giles', 'Buffy', 'Angel']


# zipping Lists
names = ["Jenny", "Alexus", "Sam", "Grace"]
heights = [61, 70, 67, 64]

names_and_heights = zip(names, heights)

print(names_and_heights)
#<zip object at 0x7f1631e86b48>

converted_list = list(names_and_heights)
print(converted_list)
# [('Jenny', 61), ('Alexus', 70), ('Sam', 67), ('Grace', 64)]
