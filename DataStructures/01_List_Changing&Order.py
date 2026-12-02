# CHANGING:

"""
ADDING NEW ITEMS:
    - .append('value'): It appends the value at the end of the list.
    - .insert(index, 'value'): Insert the value at specific position/Index 
"""
print("-"*15, " Adding new Items ", "-"*15)

letters = ['a', 'b', 'c']
letters.append('x')
print("letters.append('x'): ", letters)

letters.insert(0, 'm')
print("letters.insert(0, 'm')", letters)

matrix = [
    ['a', 'b', 'c'],
    ['d', 'e', 'f'],
    ['g', 'h', 'i']]

# matrix.append('k') - this will create a new row in the matrix
matrix[-1].append('j')
print("matrix[-1].append('j'): ", matrix)

matrix[0].insert(0, 'x')
print("matrix[0].insert('x'): ",matrix)


"""
REMOVE ITEMS FROM THE LIST:
    - .clear(): Removes all the items from the list.
    - .remove('value'): Deleted by Value
    - .pop(index): Deletes the value by index/ if index not provided by default last value eliminated.
"""
print("-"*15, " REMOVE ITEMS FROM THE LIST: ", "-"*15)

letters = ['a', 'b', 'c', 'd', 'e']
letters.remove('c')
print(letters)

letters.pop(3)
print(letters)

letters.pop()
print(letters)

letters.clear()
print(letters)

matrix = [
    ['a', 'b', 'c'],
    ['d', 'e', 'f'],
    ['g', 'h', 'i'],
    ['j', 'k', 'l']]

matrix.remove(['g', 'h', 'i'])
print(matrix)

matrix.pop(2)
print(matrix)

matrix[0].remove('c')
print(matrix)

matrix[1].pop(-1)
print(matrix)

matrix[1].pop()
print(matrix)

"""
UPDATE IN LIST:
    - variable[index] = new Value
    - variable[index][index] = new Value
"""
print("-"*15, " UPDATE IN LIST: ", "-"*15)

letters = ['a', 'b', 'c', 'd', 'e']

letters[0] = 'Maria'
print(letters)

letters[-1] = 'Sam'
print(letters)

matrix = [
    ['a', 'b', 'c'],
    ['d', 'e', 'f'],
    ['g', 'h', 'i']]

print("Old: ",matrix[2])
matrix[2] = ['j', 'k', 'l']
print("New: ",matrix[2])

matrix[1][2] = 'x'
print(matrix[1])

# ORDER: ASC or DESC

"""
SORTING LIST: 
    - .sort(): Sort the list in Ascending Order.
    - .sort(reverse = True): Sort the list in Descending Order.
    - sorted(): this function sorts the data without changing the the actual list.
"""
print("-"*15, " SORTING LIST: ", "-"*15)

number = [6, 17, 86, 42, 21, 39]
number.sort()
print(number)

number = [6, 17, 86, 42, 21, 39]
number.sort( reverse=True )
print(number)

number = [6, 17, 86, 42, 21, 39]
new_list = sorted(number)
print(new_list)

number = [6, 17, 86, 42, 21, 39]
new_list = sorted(number, reverse=True)
print(new_list)

"""
In matrix Sorting: 
    - It sorts the first item of each inner list.
    - If the items of the 1st position are same then it will check 2nd Position.
"""
matrix = [
    ['a', 'h', 'k'],
    ['v', 'x', 'r'],
    ['o', 'e', 'q']]

matrix.sort()
print(matrix)

matrix = [
    ['a', 'x', 'k'],
    ['a', 'e', 'r'],
    ['v', 'e', 'q']]

matrix.sort()
print(matrix)

matrix = [
    ['a', 'h', 'k'],
    ['x', 'd', 'r'],
    ['o', 'e', 'q']
    ]

matrix[1].sort() # It only sorts the inner list at index 1
print(matrix[1])

# sorted()

matrix = [
    ['a', 'h', 'k'],
    ['a', 'e', 'r'],
    ['a', 'e', 'q']
    ]

print("OLD: ",matrix)
new_matrix = sorted(matrix)
print("NEW: ",new_matrix)

"""
REVERSING LIST: Flipping the list
    - .reverse(): Its a Method. First become last and last become first.
    - reversed(): Its a Function. It reverts the data without changing the original List.

    NOTE: Reverse Creates an Iterator not the actual list, to see the list cast it with the help of 'list()'. 
"""
print("-"*15, " REVERSING LIST: ", "-"*15)

number = [6, 17, 86, 42, 21, 39]
number.reverse()
print(number)

number = [6, 17, 86, 42, 21, 39]
new_list = reversed(number)
print(new_list)  # It Gives Iterator as an Output
print(number, "--Reverse--> " , list(new_list))