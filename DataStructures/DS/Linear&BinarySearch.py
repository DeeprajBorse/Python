nums = [74, 54, 63, 58, 96, 14, 26, 25, 38, 56, 85]

# O(n)
def linear_search(num, target):
    for i in range(len(num)):
        if(num[i] == target):
            return i
    return None   



result = linear_search(nums, 85)
print("Number is at Index: ", result)

# Binary Search:
# O(logn)

def binary_search(num, target):
    left = 0
    right = len(num) - 1

    while left < right:
        middle = (left + right) // 2

        if num[middle] == target:
            return middle
        elif num[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1
nums = [74, 54, 63, 58, 96, 14, 26, 25, 38, 56, 85]
new_nums = sorted(nums)
print(new_nums)
result = binary_search(new_nums, 26)
print("Number is at Index: ", result)
                