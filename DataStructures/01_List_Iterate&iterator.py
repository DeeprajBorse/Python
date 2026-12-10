"""
ITERATOR: Its the machine/Engine that helps us to perform Iteration
ITERABLE: It is anything that have sequence of Items
"""

# enumerate(iterable): IT returns a tuple of (index, value)

names = ['Sam', 'Alex', 'David', 'Maria'] 

for i, name in enumerate(names):
    print(f"{name} is at Index:{i}")

print(list(enumerate(names)))    

def longest_substring(word: str):
    charset = {}
    left = 0
    max_length = 0

    for right, char in enumerate(word):
        if char in charset and charset[char] >= left:
            left = charset[char] + 1

        charset[char] = right
        max_length = max(max_length, right - left + 1)

    return max_length

word = 'aabdsacdcdsjk'
print(longest_substring(word))

# reversed(): It reverse the List But here also it returns the Iterator we need to convert it into list

names = ['Sam', 'Alex', 'David', 'Maria'] 

print(list(reversed(names)))

# zip(): It combines two or more sequence in the group of tuples

lst1 = ['a', 'b', 'c']
lst2 = [1, 2, 30]
lst3 = [True, False]

print(list(zip(lst1, lst2, lst3)))

# map(transformation, list): It is the fastest way to do Data Transformation.
# It also returns a Iterator we need to convert this into the list 

city = [" MumBai ", "  PUNE ", "bANGlOrE", "nASHIK ", " Hydrabad"]

print(list(map(lambda x: x.strip().lower(), city)))

for c in map(lambda x: x.strip().lower(), city):
    print(c)

# filter(filter-function, Iterable): Easy Way to Filter Data

mixed = [None, "sam", "", 124, "name1230", False, 0 ]

print(list(filter(None, mixed)))
print(list(filter(bool, mixed)))

lst = ["12546", "Sam", "Daniel"]
print(list(filter(str.isalpha, lst)))