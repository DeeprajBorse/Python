"""
Analyze: 
    - max(): Find Extreme High. 
    - min(): Find Extreme Minimum. 
    - sum(): Find total by summing values in list.  (Only For Numeric Values)
    - len(): Find Length of list.
"""

lst = [1, 5, 9, 7, 11]
print(f"MAX: {max(lst)}")
print(f"MIN: {min(lst)}")
print(f"SUM: {sum(lst)}")
print(f"Length: {len(lst)}")

alpha = ['p', 'a', 'y', 'm', 'z', 'k']
print(f"Max: {max(alpha)}")
print(f"Min: {min(alpha)}")
print(f"Length: {len(lst)}")

# -----------------------------------------------------------
"""
"Completeness and Existance Check":
    - any(): returns True when there is atleast one real/True Value.
    - all(): returns True when there are all real/True Value.
"""
print("\n","-"*15, "Completeness and Existance Check", "-"*15)

num = [12, 15, 14, 26, 5, 8, 16]
print(any(n % 2 ==0 for n in num))
print(all(n % 2 ==0 for n in num))

# -----------------------------------------------------------
"""
"Search and count":
    - .count(): returns how may times a value appears.
    - .index(): returns the position of the first occurence of the value.
"""
print("\n","-"*15, "Search and count", "-"*15)

lst = [1, 2, 5, 2, 9, 6, 2]
print(f"'2' Appears {lst.count(2)} Times")
print(f"1st occurrence of number '2' is at index lst[{lst.index(2)}]")

"""
"Membership and Identity"
    - in: Cheaks is the value present in the sequence or not.
    - is: Check the identity/MemoryLocation in of your items not the values from your lists.
"""
print("\n","-"*15, "Search and count", "-"*15)

names = ['Maria', 'Samuel', 'Sam', 'Kumar', 'John']
names2 = ['Maria', 'Samuel', 'Sam', 'Kumar', 'John']
n = names

print(f"'Sam' in {names}: {'Sam' in names}")
print(f"Is {names} is {names2}: {names is names2}") # Here we Check The Objects
print(n is names)
print(names == names2) # Here we Check the Values

"""
'Comparision Operator'
    ==, >=, <=, !=, >, <
"""
print("\n","-"*15, "Comparision Operator", "-"*15)

numbers1 = [14, 15, 21, 11, 12, 4]
numbers2 = [14, 15, 21, 11, 12, 4]
numbers3 = [14, 6, 8, 15, 14, 21]

print(f"{numbers1} == {numbers2}: {numbers1 == numbers2}")
print(f"{numbers1} != {numbers2}: {numbers1 != numbers2}")
print(f"{numbers1} != {numbers3}: {numbers1 != numbers3}")
print(numbers1 >= numbers3)
print(numbers1 > numbers3)
print(numbers1 <= numbers3)
print(numbers1 < numbers3)