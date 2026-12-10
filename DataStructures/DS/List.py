marks = [85, 65, 75, 74, 89, 73, 90, 95, 80]

# Access O(1)
print(marks[0])  # Output: 85
print(marks[-1])  # Output: 80

# Insert
# O(1): Inserting at the End using append()

marks.append(100)
print(marks)

# O(n): Inserting at the any position using insert()
marks.insert(2, 70)  # Insert 70 at index 2
print(marks)

# Delete
# O(1): Deleting from the End using pop()

marks.pop()  # Removes the last element
print(marks)

# O(n): Deleting from any position
marks.pop(2)  # Removes the element at index 2
print(marks)

marks.remove(65)  # Removes the first occurrence of 65
print(marks)

marks = [85, 65, 75, 74, 89, 73, 90, 95, 80]
# Slicing: 

print(f"marks: {marks[2:5]}")
print(f"marks: {marks[:4]}")
print(f"marks: {marks[3:]}")
print(f"marks: {marks[::2]}")

print(f"marks: {marks[::-1]}")  # Reverses the list

print("-" * 15, "List Comprehension", "-" * 15)

marks = [
    mark
    for mark in marks 
    if mark >= 75
]
print(marks)  # Output: [85, 75, 89, 90, 95, 80]

names = [' John ', '  SAM ', 'RoBin', ' ALIce ', ' BOB  ']
names = [
    name.strip().capitalize()
    for name in names
    if len(name.strip()) > 3
]
print(names)

