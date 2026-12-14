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
