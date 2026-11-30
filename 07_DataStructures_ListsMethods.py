# LIST METHODS

# .insert( )

store_line = ["Karla", "Maxium", "Martim", "Isabella"]

store_line.insert(2, "Vikor")
print(store_line) 
# ['Karla', 'Maxium', 'Vikor', 'Martim', 'Isabella']

# .pop( )
fruits = ["apple", "banana", "pear"]
fruits.pop(1) # If no number is specified, the last item will be removed
print(fruits)
# ['apple', 'pear']

# .range( )
number_list = range(5)
print(number_list)
print(list(number_list))
# range(0, 5)
# [0, 1, 2, 3, 4]

my_list = range(2, 7)
print(list(my_list))
# [2, 3, 4, 5, 6]

my_range2 = range(2, 9, 2)
print(list(my_range2))
# [2, 4, 6, 8]

my_range3 = range(1, 100, 10)
print(list(my_range3))
# [1, 11, 21, 31, 41, 51, 61, 71, 81, 91]

# .len( )
my_list = [1, 2, 3, 4, 5]
print(len(my_list))
# 5

my_range = range(0, 10, 5)
length_of_range = len(my_range)
print(length_of_range)
# 2


