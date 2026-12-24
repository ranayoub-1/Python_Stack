
# 1. Countdown
def countdown(num):
    result = []
    for i in range(num, -1, -1):
        result.append(i)
    return result

print(countdown(5))


# 2. Print and Return
def print_and_return(arr):
    print(arr[0])
    return arr[1]

print(print_and_return([1, 2]))


# 3. First Plus Length
def first_plus_length(arr):
    return arr[0] + len(arr)

print(first_plus_length([1, 2, 3, 4, 5]))


# 4. Values Greater than Second
def values_greater_than_second(arr):
    if len(arr) < 2:
        return False

    result = []

    for i in arr:
        if i > arr[1]:
            result.append(i)

    print(len(result))
    return result

print(values_greater_than_second([5, 2, 3, 2, 1, 4]))
print(values_greater_than_second([3]))


# 5. This Length, That Value
def length_and_value(size, value):
    result = []

    for i in range(size):
        result.append(value)

    return result

print(length_and_value(4, 7))
print(length_and_value(6, 2))
