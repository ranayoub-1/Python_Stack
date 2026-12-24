
# 1. Biggie Size
def biggie_size(arr):
    for i in range(len(arr)):
        if arr[i] > 0:
            arr[i] = "big"
    return arr

print(biggie_size([-1, 3, 5, -5]))


# 2. Count Positives
def count_positives(arr):
    count = 0
    for num in arr:
        if num > 0:
            count += 1
    arr[-1] = count
    return arr

print(count_positives([-1, 1, 1, 1]))
print(count_positives([1, 6, -4, -2, -7, -2]))


# 3. Sum Total
def sum_total(arr):
    total = 0
    for num in arr:
        total += num
    return total

print(sum_total([1, 2, 3, 4]))
print(sum_total([6, 3, -2]))


# 4. Average
def average(arr):
    total = 0
    count = 0
    for num in arr:
        total += num
        count += 1
    return total / count

print(average([1, 2, 3, 4]))


# 5. Length
def length(arr):
    count = 0
    for num in arr:
        count += 1
    return count

print(length([37, 2, 1, -9]))
print(length([]))


# 6. Minimum
def minimum(arr):
    if not arr:
        return False

    min_value = arr[0]
    for num in arr:
        if num < min_value:
            min_value = num
    return min_value

print(minimum([37, 2, 1, -9]))
print(minimum([]))


# 7. Maximum
def maximum(arr):
    if not arr:
        return False

    max_value = arr[0]
    for num in arr:
        if num > max_value:
            max_value = num
    return max_value

print(maximum([37, 2, 1, -9]))
print(maximum([]))


# 8. Ultimate Analysis
def ultimate_analysis(arr):
    return {
        "sumTotal": sum_total(arr),
        "average": average(arr),
        "minimum": minimum(arr),
        "maximum": maximum(arr),
        "length": length(arr)
    }

print(ultimate_analysis([37, 2, 1, -9]))


# 9. Reverse List
def reverse_list(arr):
    for i in range(len(arr) // 2):
        temp = arr[i]
        arr[i] = arr[len(arr) - 1 - i]
        arr[len(arr) - 1 - i] = temp
    return arr

print(reverse_list([37, 2, 1, -9]))
