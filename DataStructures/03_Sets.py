"""
SETS:
- Set is UNORDERED.
- Set is Unique. (No Duplicates Allowed). [No error if duplicate, it simply eliminated extra] 
- Set is NOT INDEXED
- Set is mutable. (changable)
"""

nums = {1,2,3,4,5,4,5} # Here it has duplicated but it will automatically eliminate the extra whithout showing any error.
print(nums)

mixed = {"Marry", 0, 123, True, 'c'}
print(mixed)

# NOTE: As set are unordered and not indexed we cant access any specific element inside the set using var[index].
# But we can check if that specific element present in the set using 'in' operator.
print("Marry" in mixed)

num = {1,2,3,4,5,6,(7,8)}
print(num)
# In upper case it always has same output as num though we know set is unorderd its happening because the hash value of samaller value is integer itself eg. val: 1 has hash value 1.

# SET METHODS:

"""
NOTE:   OPERATIONS                               SHORTCUT
        .add() 
        .discard()
        .update()                    --------->     |=
        .union()                     --------->     |
        .intersection()              --------->     &
        .difference()                --------->     -
        .symmetric_difference()      --------->     ^
"""

# .add(): It insert the item somewhere in set, but only if its new.
var = {"Megha", "Kumar", "Maria", "Daniel"}
print(var)
var.add('Alex')
print(var)
var.add("Kumar")  # It will not add this because its already present in the set. 
print(var)



# .update: It merges another group of value (iterables) into the set. [If Duplicate in the sequence it simply eliminates]

num = {21,12,53,24,85,46,(37,58)}
print(num)
num.update({52,77})
print(num)

#NOTE: We can use shortcut as '|=' for updating 
num |= {40, 15, 66}
print(num)

# Deletion from the set().

# .remove(value): Here catch is if we didnt find the value in the set it simply throws the error.

digit = {45,85,63,12,75,93}
print(digit)
digit.remove(75)
print(digit)
# digit.remove(100)  This Line will give an error because 100 isnt present in the set.

# Hence to overcome the drawback of '.remove(value)' we use '.discard(value)'
# .discard(value): It eliminated the value if exist, and does nothing if value does not exist.
names = {"Megha", "Maria", "Harry", "Raj", "Sandeep"}

names.discard("Sandeep")
print(names)

names.discard("Alex") # Here in this case it will do nothing as value not present in the set.
print(names)

# We can also eliminate using '.pop()',But here is risk it will randomly eliminate any value from the set.

# Use this when you make Lucky Draw Game. Else Dont use it will complicate the thing always preferr '.discard()'
names.pop()
print(names)



# ------------------------------------- SET METHODS ------------------------------------------------
# SET MATH METHODS:

# UNION: It gives every unique value from both sets. 
# We use: 'var1.union(var2)' or 'var1 | var2'
# Here on which side which value we are keeping didnt matter.

a = {50,60,70}
b = {70,90,40,50}
print("a.union(b):",a.union(b))
print("a | b: ", a | b)

div_A = {"Maria", "Megha", "Samuel"}
div_B = {"Max", "Arvind", "Aren"}
combined = div_A | div_B
print(combined)

# INTERSECTION: It returns only the shared elemet between two sets.
# We use: 'var1.intersection(var2)' or 'var1 & var2'
# Here on which side which value we are keeping didnt matter.

a = {50,60,70}
b = {70,90,40,50}

print("a.intersection(b):",a.intersection(b))
print("a & b:",a & b)

# DIFFERENCE: It its alike an left anti join. i.e. It onlyy shows those elements in sets which arent in right set.
# We use: 'var1.difference(var2)' or 'var1 - var2'
#NOTE: Here on which side which value we are keeping matter very much.

a = {50,60,70,80}
b = {70,90,40,50,20}

print("Elements Only In A not in B:",a.difference(b))  # Only A
print("Elements Only In B not in A:",b.difference(a))  # Only B

# Shortcut:
print("a - b:",a - b)
print("b - a:",b - a)

# SYMMETRIC DIFFERENCE: It is compliment of Intersection. It only displays/find non shared values between sets.
# We use: 'var1.symmetric_difference(var2)' or 'var1 ^ var2'
# Here on which side which value we are keeping didnt matter.

a = {50,60,70,80}
b = {70,90,40,50,20}
print("a.symmetric_difference(b):", a.symmetric_difference(b))
print("a ^ b:",a ^ b )


# ---------------------------------------- SET RELATIONSHIP METHODS --------------------------------------

# .issubset(): Returns True if all the elements in the set exist in other set.

a = {50,60,70,80,90,100}
b = {50,60,70}

print(f"{b} Is a Subset of {a}: {b.issubset(a)}")

# .issuperset(): Returns True when it includes all items of the other set into it. [opposite of subset]

print(f"{a} Contains Every element of {b}: {a.issuperset(b)}")

# .isdisjoint(): Returns True when there are 2 fully independent sets, i.e. nothing comman between two sets

print(f"{a}.isdisjoint({b}):", a.isdisjoint(b))
num1 = {4, 5, 6}
num2 = {7,8,9}

print(f"{num1}.isdisjoint({num2}): {num1.isdisjoint(num2)}")

# ------------------------------- COPY ----------------------------------------
# COPYING:

# SHALLOW COPY: Here only Top layer is copied changes made to inner layer refelect to set.
a = {50,60,70,80,90,100}
b = a.copy()
print(b)

# Here a we know 'set()' is Unordered so we cant perform any operation into innerlevel of nested list, also if be want any nested type of set we can have it by having a tuple inside a set.
matrix = {(1,2,3),(4,5,6)}
copy = matrix.copy()
copy.add((7,8,9))

# NOTE: If we only want set to be present into nested set. We can do it with the help of 'frozenset()'.
# frozenset(): It is an immutable version of python set. Once created its element cannot be added and removed, making it hashable and valid inside an outer set.
matrix = {frozenset({1,2,3}), frozenset({4,5,6})}
print(matrix)

# We can also perfrom copy by importing copy library.
import copy

num = {50,60,70,80,90,100}
print(num)

# Shallow Copy:
shallowCopy = copy.copy(num)
print(shallowCopy)

# DeepCopy: It copyies the data to the inner level. In List we use it to perform update copy at inner level without updating original one.
deepcopy = copy.deepcopy(num)
print(deepcopy)

# Combining data:
# We can do it using .union() or |
a = {12,52,93}
b = {45,65,86}
print("Union:",a.union(b))

# We cant use '+' Operator to combine data alike we do in list and tuple.

# We can do nested sets using list or tuple outside and set inside
comb = [a, b]
print(comb)


# ----------------------------------------------------- ITERABLE (map, enumerate, filter) -----------------------------------------
# ITERABLE:

# enumerate(iterable): 

num = {50,60,70,80,90,100}
print(set(enumerate(num)))

# reversed(): As we know 'set()' is unordered so using this iterable makes no sense.

# zip(): It will from set having a tuple of 2 elements in it one from set a another from set b. Also it will preferr the len of shorter set the extra data on longer set will be eliminated.

a = {12,52,93}
b = {45,65,86,38}
print(set(zip(a,b)))

# map():  We use this iterable to perfrom data transformation onto data.
names = {" Maria ", " David ", " Taylor   ", "Justin  "}
print("Old:",names)

print("New:",set(map(str.strip, names)))

# filter(): We use this iterable to filter the data from the 'set()'.
data = {True, '', 0, 123, "Megha", 'A', "Abc@123", False, None} 
print("Raw Data:",data)
clean_data = filter(None, data)
print("Clean Data:",set(clean_data))

marks = {70,90,50,80,60,95,60}
print(set(filter(lambda x:x > 70, marks)))

# --------------------------------- LAMBDA EXPRESSION ---------------------------------------

# LAMBDA EXPRESSION: Its used to create its own custom logic.

check = lambda x: x in "Python"
print(check('n'))

names = {" MAria", " NewT on ", "  SamUE  L ", "DAnIEL "}
print("Old:",names)
clean = set(map(lambda str: str.strip().capitalize().replace(" ",""), names))
print("Clean:",clean)

result = {("Raj", 95), ("Kevin", 45), ("Sakshi", 85), ("Sam", 76), ("Remo", 63), ("David", 59)}
print("All:", result)
passed = set(filter(lambda row: row[1] > 70, result))
print("Passed:",passed)

# ------------------------------------------ SET COMPREHENSION -----------------------------------------------

# SET COMPREHENSION:
result = {(" RAJ " , 95), (" Ke vin", 45), ("SakSHI", 85), (" sam ", 76), ("  Remo ", 63), (" DANIEl ", 59)}

print("Raw:",result)
clean = {
    (r[0].strip().capitalize().replace(" ", ""), r[1])
    for r in result
    if r[1]> 60
}

print("Clean and Passes:",clean)