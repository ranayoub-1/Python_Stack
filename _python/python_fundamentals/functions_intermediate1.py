
import random


def randInt(min=0, max=100):
    # BONUS: Handle edge cases
    if min > max:
        return False

    if max < 0:
        return False

    num = random.random() * (max - min) + min
    return round(num)


# Test cases
print(randInt())
print(randInt(max=50))
print(randInt(min=50))
print(randInt(min=50, max=500))


# BONUS test cases
print(randInt(min=100, max=50))
print(randInt(max=-10))
