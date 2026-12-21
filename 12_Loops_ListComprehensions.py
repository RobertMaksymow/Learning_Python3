# Regular way
numbers = [2, -1, 79, 33, -45]
doubled = []

for number in numbers:
  doubled.append(number * 2)

print(doubled)
# [4, -2, 158, 66, -90]

# Using list comprehension 
numbers = [2, -1, 79, 33, -45]
doubled = [number * 2 for number in numbers]
print(doubled)
# [4, -2, 158, 66, -90]

# Regular way with a condition
numbers = [2, -1, 79, 33, -45]
only_negative_doubled = []

for num in numbers:
  if num < 0: 
    only_negative_doubled.append(num * 2)

print(only_negative_doubled) 
# [-2, -90]

# Using list comprehension with a condition
numbers = [2, -1, 79, 33, -45]
only_negative_doubled = [num * 2 for num in numbers if num < 0]
print(only_negative_doubled)
# [-2, -90]

# Using list comprehension with a condition (if/else)
numbers = [2, -1, 79, 33, -45]
doubled = [num * 2 if num < 0 else num * 3 for num in numbers ]
print(doubled)
# [6, -2, 237, 99, -90]

numbers = [2, -1, 79, 33, -45]

no_if   = [num * 2 for num in numbers]
if_only = [num * 2 for num in numbers if num < 0]
if_else = [num * 2 if num < 0 else num * 3 for num in numbers]
print(no_if)
print(if_only)
print(if_else)