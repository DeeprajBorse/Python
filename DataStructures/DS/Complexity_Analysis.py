# Complexity Analysis:

# O(1)
from ast import Return


names = ['Maria', 'David', 'Alex', 'Sam', 'Robin']
print(names[0])

# O(logn)

def find_name(names, target):
    left = 0
    right = len(names) - 1

    while left <= right:
        mid = (left + right) // 2

        if names[mid] == target:
            return mid

        elif names[mid] < target:
            left = mid + 1                
        else:
            right = mid - 1
            
    return -1   

check_result = find_name(names, 'Sam')

if check_result != -1:
    print(f'Found at index: {check_result}')
else:
    print('Not Found')    


# O(n)
def find_names_linear(names, target):
    for i in range(len(names)):
        if names[i] == target:
            return i
    return -1

check_result = find_names_linear(names, 'Robin')

if check_result != -1:
    print(f'Found at index: {check_result}')    
else:
    print('Not Found') 


# O(n^2)

num = [1, 2, 1, 8, 6, 5, 1, 3, 4, 5]  

def find_duplicates(numbers):
    for i in range(len(numbers)):
        for j in range(i+1, len(numbers)):

            if i != j and numbers[i] == numbers[j]:
                return False
            else:
                return True    

check_result = find_duplicates(num)  
if check_result:
    print("Duplicates Found")
else: 
    print("No Duplicates Found")

# Same Question But in O(n) Time Complexity and O(n) Space Complexity

def find_duplicates_fast(numbers):
    unique = set()
    for n in num:
        if(n in unique):
            return True
        unique.add(n)
    return False

check_result = find_duplicates_fast(num)  
if check_result:
    print("Duplicates Found")
else: 
    print("No Duplicates Found")