
"""
Values: 
    - There are two boolean values:
    - True and False 
"""
print(True)
print(False)

# bool(): Returns True for non-Empty and non-Zero Value.
#         Returns False for Empty and Zero Value.

print(bool(12))
print(bool(""))   
print(bool(0))
print(bool())

"""
any() = Returns True if any Non Zero Value in list,etc is Present or any of the value meets the condition.
all() = Returns True if all Non Zero Value in list,etc is Present or all of the value meets the condition.
"""
numbers = [1, 2, 3, 4, 5, 6]

has_even = any(n % 2 == 0 for n in numbers)
print(f"{numbers} contains any Even: {has_even}")

has_all_even = all(n % 2 == 0 for n in numbers)
print(f"{numbers} are all Even: {has_all_even}")

# isinstance( value, type ): Checks value belong to that Data-Type
num = 20
print(isinstance(num, str))
print(isinstance(num, int))

# Comparision Operator

num1 = 20
num2 = 30
print(f"{num1 == num2}")
print(num1 > num2)
print(num1 >= num2)
print(num1 < num2)
print(num1 <= num2)
print(num1 != num2)

""" Logical Operator
and = Returns True if all the conditon are true 
or = returns true id one of the condition is true
not = It Gives Opposite vaue to the output
"""

"""
MEMBERSHIP OPERATOR
in:  Checks Value Iside anothe Value.
not in : Checks Value Not in Another Value. 
"""
fruits = ['Apple', 'Banana', 'Mango', 'Grapes']

print('Watermelon' in fruits)
print('Watermelon' not in fruits)
print('Grapes' in fruits)

"""
IDENETITY OPERATOR:
is : Checks if 2 object referring to same object in the memory, Here we are not Comparing the values We are comparing pointer location.
is not: Opposite of is

NOTE: Its Mainly used fro checking None
"""

a = 50
b = 50
print(f"a is b: {a is b}")

c = None
print( c is None)

"""
    TASK:
        Check if username is not empty and the age is greater than or equal to 18
"""

username = input("Enter Username: ")
age = input("Enter Age: ")
if(username != "" and int(age) >= 18):
    print("The Data Is Valid") 
else:
    print("The Data is Invalid")

#---------------------------------------------------------------------------------
"""
    TASK:
        Check if the password is Atleast 8 Character long and does not contains WhiteSpaces.
"""       

password = input("Enter the Password: ")
if(len(password) >= 8 and password.count(" ") == 0):
    print("Password is Valid")
else:
    print("Invalid Password")    
     

#---------------------------------------------------------------------------------
"""
    TASK:
        Check if Users Email Not Contains '@' and ends with '.com'
"""

email = input("Enter Email: ")

if(email.count('@') == 1 and email.endswith('.com')):
    print("Valid Email")
else:
    print("Invalid Email")    
  
#---------------------------------------------------------------------------------

"""
TASK:
    Check if a username is a String, not None and its longer than 5 characters.
""" 
username = input("Enter Username: ")
print(username is not None and len(username) > 5)

#---------------------------------------------------------------------------------
"""
Check if the user is either an admin or moderator. and either they are not banned or they have their verified email 
"""

user = 'admin'
is_banned = True
verify_email = True
print((user == 'admin' or user == 'moderator') and (is_banned or verify_email))

