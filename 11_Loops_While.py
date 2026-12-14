count = 0
while count <= 3:
  # Loop Body
  print(count)
  count += 1
  # Any other code at this level of indentation will
  # run on each iteration


countdown = 10
while countdown >= 0:
  print(countdown)
  countdown -= 1
print("We have liftoff!")

# Iterating while loop list
ingredients = ["milk", "sugar", "vanilla extract", "dough", "chocolate"]
length = len(ingredients)
index = 0

while index < length:
  print("Shopping list item: " + ingredients[index])
  index += 1
