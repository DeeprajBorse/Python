"""
COPY:
    - '=': Assignment operator, creates a reference to the original list. 
    - Shallow Copy: Creates a new list, but the elements are references to the original elements.
    - Deep Copy: Creates a new list and recursively copies all elements, ensuring no shared references.
"""
print("-"*15, "Shallow Copy", "-"*15)
# .copy() method creates a shallow copy of the list.
original_list = [1,2,5,6,8,9]

shallow_copy = original_list.copy()
shallow_copy.append(7)
shallow_copy.remove(1)

print(f"Original List: {original_list}")  
print(f"Shallow Copy: {shallow_copy}")  


matrix = [[1, 2], [3, 4], [5, 6]]

copy = matrix.copy()
# Here It is working at only one level so we need another techinque for solving this problem
copy.append([7, 8])
copy[0].insert(0, 9)

print(f"Original Matrix: {matrix}")
print(f"Copied Matrix: {copy}")
print(matrix[1] is copy[1])

# deepcopy(): It is a Complete Independent Copy from the list.
# we need to import copy to use this
print("-"*15, "DEEPCOPY", "-"*15)
import copy

matrix = [[1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]]

copy_matrix = copy.deepcopy(matrix)

copy_matrix.append([7, 8])
copy_matrix[0].insert(0, 9)

print("Original Matrix: ", matrix)
print("Copy Matrix: ", copy_matrix)

print(matrix is copy_matrix)

# COMBINE DATA
print("-"*20, "Combine Data", "-"*20)

letters = ['a', 'b', 'c']
nums = [1, 2, 3, 4]

new_list = [letters, nums]
print(new_list)

# .extend: It does not create a new list, It expands the original list

letters.extend(nums)
print(letters)

letters = ['a', 'b', 'c']
nums = [1, 2, 3, 4]
"""
zip(): - combines the values from same index into tuple.
       - output is Iterator we need to convert it into list 
"""

print(list(zip(letters, nums)))

for letter, num in zip(letters, nums):
    print(letter," ", num)
    