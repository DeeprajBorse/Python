# String Functions

"""
TYPES
    - type(): This Function returns the Data Type of the variable
    - str(): This Function is used to convert the given value into String
"""
number = 123
print(f"Data Type of {number} is: {type(number)}")

name = "Alex"
print(type(name))

age = 35
print(name + " is " + str(age) + " years old.")
print(type(age))
age = str(age)
print(type(age))

print("-" * 20)
"""
MATH: 
    -len(): It Calculates Length of characters in the String
    -count(): It Counts the number of occurrences of a substring in the given string
"""
digit = "123456789"
print(f"Length of {digit} is: {len(digit)}")

para = ''''
Python is a High Level Programming Language.
Python is Easy to Write and Understand.
I am Loving to write code in python.
'''

print(para.count("Python"))  # As python is case sensitive, it will not count python from 3rd line.

check = "$78954624"
if(check.count("$") != 0):
    print("It is Nota valid Number")

"""
# Check Password and Email
password = input("and Enter Your Password: ")

if(len(password) < 8 or password.count(" ") != 0):
    print("Password is too short or Invalid.")
else:
    print("Password is valid.")    

email = input("Enter Your Email: ")
if(email.count("@") != 1 or email.count(".") == 0):
    print("Email is Invalid.")
"""
"""
TRANSFROMATION: 
    - replace(): This Function is used to replace a substring with another substring in the given string.
    - '+' : It is used to join the elements of a list into a single string with a specified separator.
    -split(): It divides the string into a list of substrings based on the given separator.

EXTRATION: 
    - indexing: It is used to access individual characters in a string using their index positions.
    - slicing: It is used to extract a portion of the string by specifying the start and end index.    
"""        
date = "2026/02/20"
print(date.replace("/", "-"))

amt = "$1,299.89"
print(amt.replace("$","").replace(",", ""))

first_name = "Alex"
last_name = "Johnson"
full_name = first_name + " " + last_name
print(full_name)

 # f-String is used to format the string in a more readable way.
Age = 24
is_adult = True
print("Name: " + full_name + " | Age: " + str(Age) + " | Adult: " + str(is_adult))
print(f"Name: {full_name} | Age: {Age} | Adult: {is_adult}")

csv_data = "1101-Raj-India-99865896-AI Specialist-24-M"
print(csv_data.split("-"))

stamp = "2026-05-20 19:30:60"
print(stamp.split(" ")[0].replace("-", "/"))
print(stamp.split(" ")[1].replace(":","-"))
print(stamp.split(" "))
"""
Challenge:
Replace Every Symbol, ExtraSpaces from the Mobile Number Given Below and provide me the Clean Numeric Value.
Mobile Number: +49 (176) 123-4567
"""
number = "+49 (176) 123-4567"
clean_number = number.replace("+","").replace("(", "").replace(")","").replace(" ","").replace("-", "")
print(f"{number} Clean Numeric Value is: {clean_number}")

# String Repetition 
print("ha" * 3)

#Indexing
city = "United States of America"
print(city[2])
print(city[-4])

# Slicing
print(city[0:6])
print(city[-7:])
print(city[0:12:2])  # [start:stop:step]  step is optional, default is 10

mobile_num = "+91 9887458569"
print(mobile_num[mobile_num.find(" ")+1:])  # It will print the number after space.

"""
Challenge:
Turn the messy String into a single clean summary with name, role and age.

"968-Maria, ( D@t@ Engineer );; 27y  "
"""
data = "968-Maria, ( D@t@ Engineer );; 27y  "
name = data[4:9].lower().strip()
role = data[13:-10].lower().strip().replace("@", "a")
age = data[-5:-2].strip()

print(f"name = {name} | role: {role} | age: {age}")

print('-' * 20)

"""
CLEANING:
    - Clean WhiteSpaces:
            - lstrip(): It removes the whitespaces from left side of the string.
            - rstrip(): It removes the whitespaces from right side of the string.
            - strip(): It removes the whitespaces from both sides of the string.
    - Clean Cases:
            - lower(): It converts the string into lower case.
            - upper(): It converts the string into upper case.
            - title(): It converts the first character of each word into upper case.
            - capitalize(): It converts the first character of the string into upper case.        
"""

space = "   Python is a High Level Programming Language.   "
print(space.lstrip())
print(space.rstrip())
print(space.strip())

hash = "#####ABC#####"
print(hash.lstrip("#"))
print(hash.rstrip("#"))
print(hash.strip("#"))

sent = "hEy i am leaRNing PYthon"
print(sent.lower())
print(sent.upper())
print(sent.title())
print(sent.capitalize())

role = "  Engineering"
if(len(role) != len(role.strip())):
    print("Contains Extra Spaces")

if(len(role) > len(role.rstrip())):
    print(f"There are {len(role) - len(role.rstrip())} Whitespaces on Right.")
elif(len(role) > len(role.lstrip())):
    print(f"There are {len(role) - len(role.lstrip())} Whitespaces on Left.")
else:
    print("It has zero WhiteSpaces")

"""
SEARCH:
    - startswith()  - returns bool value.
    - endswith()   - returns bool value.
    - find()  - returns starting position of substring.
    - 'substring' in MainString  - returns bool value.
"""              


date = "2026-FEB-20"

print(date.startswith("2026"))
print(date.endswith("20"))
print("Feb" in date)
print(date.find("FEB"))

phone_list = ["+91 9856985698", "+41 4521458963", "+01 7895234658"]

for i in phone_list:
    print(i[i.find(" ")+1:])

print("-" * 20)

"""
VALIDATION:
    - isalpha(): returns true if variable only contains alphabet
    - isnumeric(): returns true if variable only conatains numeric values
    - isalnum(): returns true if variable contains alphabetical or numeric values

"""

country = "India"
print(country.isalpha())
print(country.isalnum())
print(country.isnumeric())

print(phone_list[0][phone_list[0].find(" ")+1:].isnumeric())

alnum = "ABCD12345"
print(f"{alnum} is AlphaNumeric: {alnum.isalnum()}")

