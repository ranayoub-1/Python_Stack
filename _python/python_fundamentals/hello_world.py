
# 1. Print Hello World
print("Hello World")

# 2. Print Hello Rana!
name = "Rana"
print("Hello", name + "!")
print("Hello " + name + "!")

# 3. Print Hello 42!
name = 42
print("Hello ", name, "!", sep="")

# This causes a TypeError
# print("Hello " + name + "!")

# NINJA BONUS: Fix the error
print("Hello " + str(name) + "!")

# 4. Print favorite foods
fave_food1 = "sushi"
fave_food2 = "pizza"

print("I love to eat {} and {}.".format(fave_food1, fave_food2))
print(f"I love to eat {fave_food1} and {fave_food2}.")

# NINJA BONUS: String methods
text = "hello world"

print(text.upper())
print(text.lower())
print(text.title())
print(text.count("l"))
print(text.split())
print(text.find("world"))
print(text.endswith("world"))
