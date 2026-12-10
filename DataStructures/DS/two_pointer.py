# TWO POINTER TECHNIQUE

# OPPOSITE TECHNIQUE:

# O(n) - Time Complexity
def two_pointer_opposite(arr, target):
    left = 0 
    right = len(arr) - 1

    while left < right:
        if arr[left] + arr[right] == target:
            return True
        elif arr[left] + arr[right] < target:
            left += 1
        else:
            right -= 1

    return False

arr = [1, 5, 7, 6, 8, 9, 10, 11, 13]
arr.sort()  # Sort the array first
check_result = two_pointer_opposite(arr , 18)   
print(check_result)    

# Another Example:

def two_pointer_opposite_example(arr, target):
    left = 0
    right = len(arr) - 1

    while left < right:

        if(arr[left] * arr[right] == target):
            return True
        elif arr[left] * arr[right] < target:
            left += 1
        else:
            right -= 1
    return False  

arr = [7, 1, 5, 7, 6, 8, 9, 10, 11, 13]   
arr.sort()       
check_result = two_pointer_opposite_example(arr, 65)
print(check_result)
# SAME DIRECTION TECHNIQUE:

def two_pointer_same_direction(names):
    left = 0
    for right in range(1, len(names)):

        if(names[left] != names[right]):
            left += 1
            names[left] = names [right]
    return left + 1

names = ['John', 'John', 'Sam', 'Robin', 'Alice', 'Alice', 'Bob']

check_result = two_pointer_same_direction(names)

print(check_result)  # Output: 5
print(names[:check_result])  # Output: ['John', 'Sam', 'Robin', 'Alice', 'Bob']

# Another Example:

def two_pointer_same_direction_example(num):
    left = 0
    for right in range(1, len(num)):

        if(num[left] != num[right]):
            left += 1
            num[left] = num[right]

    return left + 1

num = [14,  15, 19, 63, 74, 25, 96, 14, 47, 25, 74]
num.sort()
check_result = two_pointer_same_direction_example(num)
print(num[:check_result])  # Output: [14, 15, 19, 63, 74, 25, 96, 47]

# Two_pointers_same_direction: Two sum
nums = [4, 1, 2, 9, 8, 5, 3, 6]

def two_sum(num, target):
    left = 0
    right = len(num) - 1

    while left < right:
        if num[left] + num[right] == target:
            return [num[left], num[right]]
            
        elif num[left] + num[right] < target:
            left += 1
        else:
            right -= 1
    return []

nums.sort()
print(two_sum(nums, 5))            

def two_sum2(num, target):
    check = {}

    for i,n in enumerate(num):
        compliment = target - n

        if compliment in check:
            return [check[compliment], i]
        check[n] = i
    return [] 

nums = [4, 1, 2, 9, 8, 5, 3, 6]
print(two_sum2(nums, 7))
