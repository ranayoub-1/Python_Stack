
# Pattern 1: Explain-to-Learn Prompt

## 1. Selected Concept

Python Functions: Default Parameters and Named Arguments.

I selected this concept because I am currently learning Python functions and how to use default parameters and named arguments.

---

## 2. Weak Prompt

Explain default parameters in Python functions.

---

## 3. AI Response to the Weak Prompt

Default parameters in Python functions allow you to assign default values to parameters when defining a function. If an argument is not provided when calling the function, Python uses the default value.

For example:

```python
def greet(name="Guest"):
    print("Hello, " + name)

greet()
greet("Rana")
```

Output:

```text
Hello, Guest
Hello, Rana
```

In this example, "Guest" is the default value of the name parameter. When the function is called without an argument, it uses "Guest". When an argument is provided, it uses that value instead.

Default parameters make functions more flexible and allow them to be called with fewer arguments.

---

## 4. Improved Explain-to-Learn Prompt

Act as a beginner-friendly Python instructor.

Context:
I understand variables, conditionals, loops, lists, dictionaries, and basic Python functions.
I am currently learning default parameters and named arguments in Python.

Task:
Explain how default parameters and named arguments work in Python functions.
Show a simple code example.
Explain why default parameters are useful.
Give me a simple real-life analogy.
Explain one common mistake beginners make.
Give me one practice question to test my understanding.

Format:
Use simple English.
Use short sections.
Include one small Python code example.
Explain the example step by step.
Do not provide the answer to the practice question.

---

## 5. AI Response to the Improved Prompt

### 5.1 What are default parameters?

Default parameters are values that you assign to parameters when defining a function.

If you call the function without providing an argument for a parameter, Python uses its default value. If you provide an argument, Python uses your value instead.

### 5.2 What are named arguments?

Named arguments, also called keyword arguments, allow you to pass values to a function by specifying the parameter names.

This allows you to change specific parameter values without following their original order.

### 5.3 Simple code example

```python
def greet(name="Guest", message="Hello"):
    print(f"{message}, {name}!")

greet()
greet("Rana")
greet(message="Welcome")
greet(message="Good morning", name="Rana")
```

Output:

```text
Hello, Guest!
Hello, Rana!
Welcome, Guest!
Good morning, Rana!
```

### 5.4 Step-by-step explanation

The function greet() has two parameters:

- name has a default value of "Guest".
- message has a default value of "Hello".

Here is what happens with each function call:

| Function call | name | message |
|---|---|---|
| greet() | Guest | Hello |
| greet("Rana") | Rana | Hello |
| greet(message="Welcome") | Guest | Welcome |
| greet(message="Good morning", name="Rana") | Rana | Good morning |

When we use named arguments, Python knows exactly which parameter should receive each value, even if we change their order.

### 5.5 Why are default parameters useful?

Default parameters make functions easier to use, more flexible, and reusable. They reduce unnecessary arguments and allow you to customize only the values you want to change.

### 5.6 Real-life analogy

Imagine ordering coffee at a coffee shop.

Default coffee order:

- Size: Medium
- Sugar: 2 spoons
- Milk: Regular

Customized coffee order:

- Size: Medium
- Sugar: 0 spoons
- Milk: Regular

If you order coffee without specifying anything, you receive the default order.

If you ask for no sugar, only the sugar changes. The other options remain the same.

Default parameters and named arguments work in a similar way.

### 5.7 Common beginner mistake

A common mistake is placing a required positional parameter after a parameter that has a default value.

For example, defining a function as `def greet(message="Hello", name):` causes a `SyntaxError`.

In a normal function definition, required positional parameters must come before parameters with default values.

The correct definition is `def greet(name, message="Hello"):`.

### 5.8 Practice question

Consider the following function:

```python
def calculate_price(price, quantity=1, discount=0):
    return (price * quantity) - discount

print(calculate_price(100))
print(calculate_price(100, 3))
print(calculate_price(100, discount=20))
print(calculate_price(100, discount=10, quantity=2))
```

Your task:

Predict the output of each of the four function calls. Then explain why the third function call does not need to specify the quantity argument.

Try to answer independently before running the code to check your predictions.

---

## 6. Practice Question Answers

Note: These answers were prepared with AI assistance and reviewed as a learning exercise.

### Question 1

calculate_price(100)

Output: 100

The default quantity is 1, and the default discount is 0.

Calculation: (100 * 1) - 0 = 100

### Question 2

calculate_price(100, 3)

Output: 300

The quantity is 3, and the default discount is 0.

Calculation: (100 * 3) - 0 = 300

### Question 3

calculate_price(100, discount=20)

Output: 80

The default quantity is 1, and the discount is 20.

Calculation: (100 * 1) - 20 = 80

### Question 4

calculate_price(100, discount=10, quantity=2)

Output: 190

The quantity is 2, and the discount is 10.

Calculation: (100 * 2) - 10 = 190

### Question 5

Why does the third function call not need to specify the quantity argument?

The third function call does not need to specify the quantity argument because it already has a default value of 1.

By using a named argument, I can change the discount without changing the quantity. Python automatically uses the default value for quantity.

### Expected Output

```text
100
300
80
190
```

---

## 7. Comparison Between the Two Prompts

| Criteria | Weak Prompt | Improved Prompt |
|---|---|---|
| Explanation | General | Clear and detailed |
| Default parameters | Explained | Explained clearly |
| Named arguments | Not explained | Explained with examples |
| Code example | Basic example | Multiple function calls |
| Step-by-step explanation | Limited | Included |
| Real-life analogy | Not included | Coffee shop example |
| Common mistakes | Not included | Explained |
| Practice question | Not included | Included |
| Learning level | Not specified | Beginner-friendly |

The weak prompt provided a basic explanation of default parameters, but it did not explain named arguments or include a practice question.

The improved prompt provided a more structured and detailed response. It included examples, a real-life analogy, a common mistake, and a practice question.

---

## 8. Reflection

The improved Explain-to-Learn Prompt helped me learn more than the weak prompt because it provided a clearer and more detailed explanation based on my current knowledge.

The code example, step-by-step explanation, real-life analogy, and common beginner mistake helped me understand default parameters and named arguments more effectively.

The practice question showed me how default parameters and named arguments can be used in different function calls.

I learned that providing clear context, specific instructions, and a structured format helps AI generate more useful educational responses.

In the future, I will use the Explain-to-Learn pattern when learning new programming concepts.
