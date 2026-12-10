# LEFT --> RIGHT

marks = [85, 65, 75, 74, 89, 73, 90, 95, 80]
for mark in marks:
    print(f"Marks: {mark}")

print("-" * 30)

for i in range(len(marks)):
    print(f"Marks: {marks[i]}")

# RIGHT --> LEFT

print("-" * 30)
for mark in reversed(marks):
    print(f"Reversed Marks: {mark}")

print("-" * 30)
for i in range(len(marks) - 1, -1, -1):
    print(f"Reversed Marks: {marks[i]}")   

print("-" * 30)
for mark in marks[::-1]:
    print(f"Reversed Marks: {mark}")     