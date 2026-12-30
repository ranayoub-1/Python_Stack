class Stack:
    def __init__(self, capacity):
        self.capacity = capacity
        self.array = [None] * capacity
        self.top = -1

    def is_empty(self):
        return self.top == -1

    def is_full(self):
        return self.top == self.capacity - 1

    def push(self, value):
        if self.is_full():
            print("Stack Overflow")
            return False

        self.top += 1
        self.array[self.top] = value
        print(f"{value} pushed into stack")
        return True

    def pop(self):
        if self.is_empty():
            print("Stack Underflow")
            return None

        value = self.array[self.top]
        self.array[self.top] = None
        self.top -= 1
        return value

    def peek(self):
        if self.is_empty():
            print("Stack is empty")
            return None

        return self.array[self.top]

    def display(self):
        print("Elements present in stack:")

        for i in range(self.top, -1, -1):
            print(self.array[i])


# Test the stack
stack = Stack(3)

print("Is empty:", stack.is_empty())

stack.push(10)
stack.push(20)
stack.push(30)

print("Is full:", stack.is_full())

stack.push(40)

print(stack.pop(), "popped from stack")
print("Top element is:", stack.peek())

stack.display()

stack.pop()
stack.pop()
stack.pop()

print("Is empty:", stack.is_empty())

stack.peek()