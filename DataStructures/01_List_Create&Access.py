# Create a List:
# Empty List:
empty = []
print(empty)

# Alphabetical List
letters = ['a', 'b', 'c', 'd']
print(letters)

# Numeric List
numbers = [1, 2, 3, 4, 5]
print(numbers)

# Mixed List
mixed = ['Sara', True, 5, 20.5, 'a', '', None]
print(mixed)

# list(): Using this we can make any iterable sequence into list.

name = "Deepraj"
print(list(name))

# We can only do this for iterable Sequence: 
# num = 12356
# print(list(num)) -- Here we will get Error.

# Nested Lists
matrix = [['a', 'b', 'c'], ['d', 'e', 'f']]
print(matrix)

print("\n","-"*15, "INDEXING & SLICING", "-"*15)
# INDEXING & SLICING
lst = [1, 2, 3, 4, 5, 6, 7]
print(lst)
print(f"{lst[1]}, { lst[-1]}, {lst[5]}")
print(lst[1:-2])

print("-"*30)
matrix = [['a', 'b', 'c'], ['d', 'e', 'f', 'g', 'h',], [ 'i', 'j', 'k', 'l', 'm']]
print(matrix)
print(matrix[1])
print(matrix[-1])
print(matrix[-1][0])

print(matrix[-1][:3])
print(matrix[1][2:])
print(matrix[1:])

# UNPACKING LISTS: It is opposite of creatinga list.
# RULE: Vaiable order must match the list value order.
print("\n", "-"*15, "UNPACKING LIST", "-"*15)

personal = ['Maria', 29, 'Data Engineer', 'Spain', 9854785698]

name, age, role, country, mobile = personal
print(f"I am {name}, a {age} year old {role} living in {country}.\nContact Me if you have projects for me: {mobile}.")

print("-"*15)
# *Asterisk: It collects the leftover and put it into the new List. And its Fine to Have None. 
name, *details, mobile = personal
print(f"Name: {name}")
print(f"New_list: {details}")
print(f"Contact: {mobile}")

name, *details = personal
print(f"Name: {name}")
print(f"New_list: {details}")

*details, mobile = personal
print(f"New_list: {details}")
print(f"Contact: {mobile}")

print("-"*15)
# Skipping Items: '_' It skips/eliminates the data
personal = ['Maria', 29, 'Data Engineer', 'Spain']

name, _, role, _ = personal
print(f"Name: {name}")
print(f"Role: {role}")

# we can combine both * and _ alike '*_' : Here ir will didnt put it into new list it will simply eliminate it. But we can print it.
name, *_, country = personal
print(f"Name: {name}")
print(f"Country: {country}")
print(_)