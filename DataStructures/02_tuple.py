"""
TUPLE:
    - Tuple is Ordered
    - Tuple allows Duplicate
    - Tuple are Indexed
    - Tuple are Immutable
"""

# USE CASE: Protect your Values.

name = ('Maria', 'SARA', 'Dexter', 'michel')
print(tuple(map(lambda x: x.capitalize(), name)))

# CREATION

# This is an Empty Tuple
empty = () 
# This Tuple consists of characters
letter = ('a', 'b', 'c')
# This Tuple Consists of Numbers
numbers = (1, 2, 3)
# This Tuple Consists of Mixed Datatypes
mixed = ('a', 'Sara', True, 12, 0, '')
print(empty)
print(letter)
print(numbers)
print(mixed)

# Converting an Iterable Sequence Into List: Using tuple()

name = 'Sangam'
print(tuple(name))

num = 5
print(tuple(range(5)))

# Accessiing & Slicing

# Using Indexing we can get one item 
nums = (1, 2, 3, 4, 5, 6)
print(nums[0])
print(nums[-1])

# Using Slicing We Can get one or more items.
print("Nums Slicing:", nums[2:5])
print("Nums Slicing:", nums[:5])
print("Nums Slicing:", nums[3:])

# NESTED TUPLE:

matrix = ((1, 2, 3),( 4, 5, 6), (7, 8, 9))
print("Matrix:",matrix[0])
print("Matrix:",matrix[1][2])
print("Matrix:",matrix[1:])
print("Matrix:",matrix[1][1:])

# --------------------------------------------------------------------------------
print("-" * 20, )
# Unpacking Tuple: It is the Opposite of Creation of tuple.
person = ("Harry", 24, "Data Scientist", "Morocco")
name, age, role, country = person

print(f"{name} is {age} Years Old, A {role} from {country}.")

# *: Asterisk : It Collects the Leftovers and put them in the new List

name, *details, country = person
print(name) 
print(details) 
#  We need to convert if we want it to be a Tuple 
print(tuple(details)) 
print(country) 

# Note: Only One '*' Asterisk is allowed in unpacking

# '_' Underscore: It Simply Eliminates the Data.
# We can use as much as Underscore while Unpacking a Tuple
# Here we can Skip Writting some Info, But in Asterisk Its Not Possible

name, _, role, _ = person
print(name)
print(role)

# '*_' Can Be Used:
name, *_,  country = person
print(name)
print(country)

#  -------------------------------------------------------------------------
print("-" * 20)

# Explore and Analyse:

# Analysing:

num = (20, 12, 24, 17, 50, 43)
# max()
print("Max:", max(num))
# min()
print("Min:", min(num))
# sum()
print("Sum:", sum(num))
# len()
print("Length of Tuple:", len(num))


# Completeness and Existance Check
# any()
result = any(n%2 ==0 for n in num)
print(result)

# all()
result = all(n%2 ==0 for n in num )
print(result)

if all(n%2 == 0 for n in num):
    print("All Are Even.")
else:
    print("Tuple is combination of even and odd ")    

# Search and Count:
#  .count()
nums = (1,3,4,1,2,2,5,8,1,9,6)    
print(f"1 is Present {nums.count(1)} times in {nums}")
# .index()
# While Searching it return the index of 1st occurrence of tha Number if Duplicate Present.
print(nums.index(2)) 

# Membership & Identity:
# in: checks if value present inside the sequence
print("5 in nums:",5 in  nums)
print("15 in nums",15 in  nums)


# Note: is only works in List Not in Tuple In this Scenario
# is: It checks the Identity of the the Items not the values
a = (1, 2, 3)
b = a
c = (1, 2, 3)
print(a is b)
print(a is c)


# NOTE: As we know Strings are Immutable so we cannot change it.
#  Hence, we cannot perform any Insertion, Updation and Deletion.

# ORDERING:

# SORTED(): We can sort the tuple only using this.
nums = (8,6,2,1,4,5,2,3)
# nums.sort()    - We cannot do sorting by using this.

# We can perform sorting of list but here we will get the output in form of list. We need to convert it into Tuple
num = tuple(sorted(nums))
print("Sorted ASC:",num) 

nums = (8,6,2,1,4,5,2,3)
num = tuple(sorted(nums, reverse=True))
print("Sorted DESC:",num)

for num in sorted(nums):
    print(num, end=" ")

# REVERSED(): We can reverse the tuple only using this.
nums = (8,6,2,1,4,5,2,3)
num = tuple(reversed(nums))
print("\nReversed:",num)

import copy
mixed = (1,2,3,[4,5])

num = copy.copy(mixed)
print("Shallow Copy:",num)

num2 = mixed[:]
print("Copy using Slicing:",num2)

num3 = tuple(mixed)
print("Using Tuple:",num3)

# Shallow copy. - It only works at Top Level not at deep level 
print("-" * 10, "Shallow Copy", "-"*10)
mixed = (1,2,3,[4,5])
num = copy.copy(mixed) # Here the list present inside the tuple, is at deep level so we need copy.deepcopy() to copy at deep level.

num[3].append(6)
print(mixed)
print(num)
print(mixed is num)

mixed = (1,2,3,[4,5])

# DEEPCOPY
print("-"*10, "Deep Copy", "-"*10)

num = copy.deepcopy(mixed)
print("Deep Copy:", num)

num[3].append(6)
print("mixed:",mixed)
print("Deep Copy:", num)
print("mixed is num:",mixed is num)
# COMBINING DATA: 

print("-"*10,"Combining Data:", "-"*10)
# Using '+' Operator:
tup1 = (1, 2, 3)
tup2 = (4, 5, 6)
print("tup1:",tup1)
print("tup2:",tup2)
print("tup1 + tup2:",tup1 + tup2 )

# Nested Tuple:
comb = (tup1, tup2)
print("Nested Tuple:",comb)

# .extend(): It extends the current list into new list. But here in Tuple it dosent work.
# tup1.extend(tup2)
# print(tup1)

# zip(t1,t2): Here the output is List of tuple.

name = ("Sam", "James", "Daniel", "Michel")
marks = (75, 85, 96, 74)

report = tuple(zip(name, marks))
print("Report:",report)

# Here, if one list is longer than other, here python will stop at shorter tuple. i.e. Extra data from longer tuple will be left out.
name = ("Sam", "James", "Daniel", "Michel")
marks = (75, 85, 96, 74, 63) 
print("Length Name:",len(name),"\tLength Marks:",len(marks))

# Here Extra Marks '63' got leftout
for n, m in zip(name, marks):
    print(f"{n} got {m} marks.")


# ITERABLE:

# enumerate(iterable) - It returns a (index, values)

letters = ('a', 'b', 'c')
print(tuple(enumerate(letters)))  # Here by default index start with 0
print(tuple(enumerate(letters, start = 1))) # Here we customise index start with 1

name = ("Sam", "James", "Daniel", "Michel")
marks = (75, 85, 96, 74, 63) 

result = tuple(sorted((zip(name, marks))))
print(result)

for  i, (name, marks) in enumerate(sorted(zip(name, marks)), start = 1):
    print(f"{name} got {marks}, Secured Rank {i}.")

# map: It is fast and clean way to do Data Transformation.

name = (" maria ", " ALEX  ", " SaM ", " maria ")
print(tuple(map(str.strip, name)))
print(tuple(map(lambda x: x.strip().capitalize(), name)))

# filter(): Easy way to filter data.

mixed = ("124", "Maria", "A", "123", "True", "0")
print("All Alphabetical Values in tuple mixed:",tuple(filter(str.isalpha, mixed)))

# None removes all the Falasy Values.
mixed = (123, 0, None, '', "Megon", True, 452, "Sam", False)
print(tuple(filter(None, mixed)))

# Lambda Functions:

square = lambda x: x*x
print(square(5))

add = lambda x,y : x+y
print(add(5, 4))

check = lambda i: i in "Python"
print(check('n'))

# lambda + map
names = ("M aR Ia ", "  Sa m ", " Ka sh  iSH ", "S a R a H")
print(tuple(map(lambda x: x.strip().capitalize().replace(" ", ""), names)))

for i, n in enumerate(map(lambda x:x.strip().capitalize().replace(" ",""), names)):
    print(f"{names[i]} \t----> {n}")


# lambda + filter
data = (("Maria", 85), ("Kevin", 75), ("Dexter", 69), ("Marlo", 62), ("Harry", 90))
print(tuple(filter(lambda row: row[1] > 70, data)))


# lambda + sorting

salary = (10000, 50000, 12000, 100000, 75000)

ctc = tuple(map(lambda x: x * 12, salary))
print(ctc)
print(tuple(sorted(ctc)))


# Tuple Comprehension:
prices = (200, 410, 750, 125, 520, 420, 100)

disc_price = (
    price * 0.2
    for price in prices
    if price > 200
)
print(tuple(disc_price))

data = (("M aRia ", 85), (" KEVIN ", 75), (" DeXT er", 69), ("mar lo", 62), ("H  a r  ry", 90))

clean_data = (
    (d[0].strip().capitalize().replace(" ", ""), d[1])
    for d in data
    if d[1] > 70
)
print(tuple(clean_data))