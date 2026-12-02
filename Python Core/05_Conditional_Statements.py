"""
TASK:
    Validate the Quality and Correctness of Email Values.
    - Must not be empty
    - must contain '.' and '@'
    - Must Contain exactly 1 '@' Symbol
    - Must end with '.com', '.org', '.net'
    - Must not be longer than 254 characters
    - Must start and end with a letter or digit
"""

email = input("Enter a Email: ")
# Cleaning the Email Then Checking
email = email.strip()

if(email == ""):
    print("Email Cannot be Empty")
elif not('.' in email and '@' in email):
    print("Email Must Contain '.' and '@'")
elif (email.count('@') != 1):
    print("Email must contain exactly one '@'")    
elif not(email.endswith(('.com', '.org', '.net'))):
    print("Email Must End with '.com', '.org', '.net'")
elif (len(email) > 254):
    print("Email must not be longer than 254 Characters")
elif not(email[0].isalnum() and email[-1].isalnum()):
    print("Email Must start and end with letter or digit")
else:
    print("Email is Valid")    

"""
TASK:
    Validate the Quality and Correctness of Password
    - Must not be Empty
    - Must be atleast 8 characters
    - Must include atleast one Uppercase
    - Must Contain atleast one Lowecase
    - Must not be same as Email
    - Must not contain any spaces
    - Must Start and end with letter or digit
"""  

password = input("Enter the Password: ")

password = password.strip()

if(password == ""):
    print("Password Cannot be Empty")
elif (len(password) < 8):
    print("Password must Contain atleast 8 Characters")
elif not(any(char.isupper() for char in password)):
    print("Password Must Contain atleast one Upper Character")
elif not(any(char.islower() for char in password)):
    print("Password Must Contain atleast one Lower Character")
elif (password == email):
    print("Password and Email Should be different")
elif(password.count(' ') >= 1):
    print("Password should not contain White Spaces")
elif not(password[0].isalnum() and password[-1].isalnum()):
    print("Password Should start and end with digit or character")    
else:
    print("Valid Password")    


CountryCode = input("Enter CountryCode: ").upper()

match CountryCode:
    case 'USA':
        print("United States Of America")
    case 'IND':
        print("India")   
    case 'DE':
        print("Germany")  
    case 'UAE':
        print("United Arab Emirates")
    case 'UK':
        print("United Kingdom")
    case _: 
        print("Didn't have data ")             

