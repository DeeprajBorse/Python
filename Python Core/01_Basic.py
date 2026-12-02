# Basic Python Concepts

print("Hello")
print('Hey I am Writting In Python')
print('''Python Is a High Level Programming Language
Python is Easy to Write and Understand
Python is a Interpreted Language''')

# Comments in Python

# This is a single line comment
"""
This 
is Multi
line comment
"""

# print(): Print is a Built in function in Python Which is Used to Display Output to User On Screen.
print("Print is an Built in Function in Python")  

""" 
Excape Sequence in Python: 
\" - Double Quote
\' - Single Quote
\\ - Backslash
\n - New Line
\r - Carriage Return
\t - Tab
\b - Backspace
"""

print("Hey I am Writting in \"Python\"") # Double Quote
print('Hey I am Writting in "Python"') # Alternate Way to Do the Same

print('Hey I am Writting in \'Python\'') # Single Quote
print("Hey I am Writting in 'Python'") # Alternate Way to Do the Same

print("C:\\Users\\Language\\Python") # Backslash

print("Hey I am Writting in Python\nI am Learning Python") # New Line

print("Hey I am Writting in Python\rPython is Easy to Write and Understand") # Carriage Return

print("Python Is a High Level Programming Language\tI am Learning Python") # Tab

print("Hey I am Writting in Python\bI am Learning Python") # Backspace

"""
# Challenge:
    Display
    Your Learning Path:
        - Python Basic
        - Data Engineering
        - Data Science
        - AI 
"""
print("Your Learning Path:\n\t- Python Basic\n\t- Data Engineering\n\t- Data Science\n\t- AI ")

"""
    USE CASE:
        - We Use Escape Sequence When We Want to Print Special Characters in Python.
        - We Use Print() in order to print the result of our calculation in output screen.
"""
print("-"*20)
#--------------------------------------------------------------------------------------------
"""
    Variable: 
    - A Variable is a Container Which is Used to Store Data in Memory.
    - A Variable is a Name Which is Used to Refer to a Value Stored in Memory.
"""
x = 10 # Integer Variable
y = 20.5 # Float Variable
name = "RAJ" # String Variable
status = True # Boolean Variable

print("Integer Variable: ", x,"\nFloat Variable: ", y,"\nString Variable: ", name,"\nBoolean Variable: ", status)

z = x +20
print(z)

lang = "Python"

print("I am Learning", lang)  
print(lang, "is a High Level Programming Language")
print("Raj is Learning", lang), "Programming Language"

"""
Challenge:
Use Variable to Do Following:
    - info@datawithbaraa.com
    - support@datawithbaraa.com
    - www.datawithbaraa.com
"""

var = "datawithbaraa.com"

print("info@", var)
print("support@", var)
print("www.", var)

#------------------------------------------------------------------------------------------------
"""
Data Types in Python:
    - Integer: A Whole Number without Decimal Point.
    - Float: A Number with a Decimal Point.
    - String: A Sequence of Characters Which is Used to Represent Text.
    - Boolean: A Data Type Which Can Have Only Two Values True or False. Its "Case-Sensitive".
"""

"""
INPUT():
- It Gets The input from the USer
- We need to store the input in a variable in order to use it later if we didnt it will be discarded.
- It makes our Code Interactive
"""

a = input("Enter Number1: ")
b = input("Enter Number2: ")

print(f"Addition of {a} and {b} is: {int(a)+int(b)}")