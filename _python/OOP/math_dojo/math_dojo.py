
class MathDojo:
    def __init__(self):
        self.result = 0

    def add(self, num, *nums):
        self.result += num
        for n in nums:
            self.result += n
        return self

    def subtract(self, num, *nums):
        self.result -= num
        for n in nums:
            self.result -= n
        return self


# Create an instance
md = MathDojo()

# Test method chaining
x = md.add(2).add(2, 5, 1).subtract(3, 2).result
print(x)

# Test the add method three times
md = MathDojo()

print(md.add(5).result)
print(md.add(2, 3).result)
print(md.add(1, 2, 3).result)

# Test the subtract method three times
md = MathDojo()
md.add(30)

print(md.subtract(5).result)
print(md.subtract(2, 3).result)
print(md.subtract(1, 2, 3).result)
