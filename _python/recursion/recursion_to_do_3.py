# Recursion To Do 3

# 1. Recursive Binary Search

def rBinarySearch(arr, value, left=0, right=None):
    if right is None:
        right = len(arr) - 1

    if left > right:
        return False

    mid = (left + right) // 2

    if arr[mid] == value:
        return True

    if value < arr[mid]:
        return rBinarySearch(arr, value, left, mid - 1)

    return rBinarySearch(arr, value, mid + 1, right)


# 2. Greatest Common Factor - Subtraction

def rGCF_subtraction(num1, num2):
    num1 = abs(num1)
    num2 = abs(num2)

    if num1 == 0:
        return num2

    if num2 == 0:
        return num1

    if num1 == num2:
        return num1

    if num1 > num2:
        return rGCF_subtraction(num1 - num2, num2)

    return rGCF_subtraction(num1, num2 - num1)


# 3. Greatest Common Factor - Improved Version

def rGCF(num1, num2):
    num1 = abs(num1)
    num2 = abs(num2)

    if num2 == 0:
        return num1

    return rGCF(num2, num1 % num2)


# 4. Tarai - Bonus Challenge

def tarai(x, y, z):
    if x <= y:
        return y

    return tarai(
        tarai(x - 1, y, z),
        tarai(y - 1, z, x),
        tarai(z - 1, x, y)
    )


# 5. String In-Order Subsets - Bonus Challenge

def strSubsets(string):
    if string == "":
        return [""]

    subsets = strSubsets(string[1:])

    return subsets + [
        string[0] + subset for subset in subsets
    ]


# Test Cases

print("Recursive Binary Search:")
print(rBinarySearch([1, 3, 5, 6], 4))
print(rBinarySearch([4, 5, 6, 8, 12], 5))
print(rBinarySearch([], 5))

print("\nGreatest Common Factor - Subtraction:")
print(rGCF_subtraction(12, 18))
print(rGCF_subtraction(24, 36))

print("\nGreatest Common Factor - Improved:")
print(rGCF(12, 18))
print(rGCF(123456, 987654))
print(rGCF(0, 10))

print("\nTarai:")
print(tarai(10, 2, 9))

print("\nString In-Order Subsets:")
print(strSubsets("abc"))
print(strSubsets(""))