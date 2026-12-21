ingredients = ["milk", "sugar", "vanilla extract", "dough", "chocolate"]

for ingredient in ingredients:
    # Any code at this level of indentation 
    # will run on each iteration of the loop
    print(ingredient)

# For Loop combined with Range
for i in range(5):
    print(i)
# 0 1 2 3 4

for temp in range(6):
  print("Loop is on iteration number " + str(temp + 1))
# Loop is on iteration number 1

for char in "Python":
    print(char.upper())
# P #Y #T #H #O #N


numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for num in numbers:
    if num % 2 == 0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")

# 1 is odd #2 is even…… 

#Using break in a for loop

items_on_sale = ["blue shirt", "striped socks", "knit dress", "red headband", "dinosaur onesie"]

print("Checking the sale list!")

for item in items_on_sale:
  print(item)
  if item == "knit dress":
    break

print("End of search!")

#Using continue in a for loop
big_number_list = [1, 2, -1, 4, -5, 5, 2, -9]

for i in big_number_list:
  if i <= 0:
    continue
  print(i)

# 1, 2, 4, 5, 2

# Nested For Loops
project_teams = [["Ava", "Samantha", "James"], ["Lucille", "Zed"], ["Edgar", "Gabriel"]]

for team in project_teams:
  print(team)

# ["Ava", "Samantha", "James"] ["Lucille", "Zed"]["Edgar", "Gabriel"]

# Loop through each sublist
for team in project_teams:
  # Loop elements in each sublist
  for student in team:
    print(student)
# Ava Samantha James Lucille Zed Edgar Gabriel

# Total sales from 3 locations
sales_data = [[12, 17, 22], [2, 10, 3], [5, 12, 13]]
total_sold = 0

for location in sales_data:
  for i in location:
    total_sold = total_sold + i
  
print(total_sold)
# 96
