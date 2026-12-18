# ONLY IF

# Check Positive Number:
#            Return "Positive" if a number is greater than zero. Otherwise, return an empty string.

def positive_num(num:int) -> str:
    if(num > 0):
        return "Positive"
    return ""    

print(positive_num(30))
print(positive_num(-3))

# Check Negative Number: 
#           Return "Negative" if a number is less than zero. Otherwise, return an empty string.

def negative_num(num:int) -> str:
    if(num < 0):
        return "Negative"
    return ""

print(negative_num(-4))
print(negative_num(2))

# Check Voting Eligibility:
#            Return "Eligible" if a person's age is 18 or above. Otherwise, return an empty string.

def voting_eligiblity(age: int ) -> str:
    if age >= 18:
        return "Eligible"
    return ""

print("Voting:",voting_eligiblity(19))
print(voting_eligiblity(10))

# Check Divisibility by 5: 
#           Return "Divisible" if a number is divisible by 5. Otherwise, return an empty string.

def div_five(num:int) -> str:
    if num%5 == 0:
        return "Divisible by 5"
    return ""

print(div_five(350))
print(div_five(38))

# Convert Negative to Positive:
#           Convert a negative number into a positive number without using abs(). Keep other numbers unchanged.

def converson_p_to_n(n:int) -> int:
    if (n < 0):
        return -(n)
    return n

print(converson_p_to_n(-25))
print(converson_p_to_n(5))


# Apply Shopping Discount:
#           Apply a 10% discount if the purchase amount is greater than ₹1,000. Return the final amount.

def discount(amt: int) -> int:
    if amt > 1000:
        return int(amt * 0.9)
    return amt

print(discount(1589))
print(discount(500))
        

# Update Maximum Value:
#           Given two numbers, replace the first number with the second if the second is greater. Return the updated first number.

def upd_max_value(first:int, second:int) -> int:
    if first < second:
        first = first + second
        second = first - second
        first -= second 
        return first
    return first

print(upd_max_value(26,45))
print(upd_max_value(76,45))

# Add Passing Marks:
#           Add 5 grace marks if a student's marks are below 35. Return the updated marks.

def adding_grace_marks(marks:int) -> int:
    if marks < 35:
        marks += 5
        return marks
    return marks

print("Marks:",adding_grace_marks(30))
print("Marks:",adding_grace_marks(92))
print("Marks:",adding_grace_marks(24))

# Apply Delivery Charge:
#           Add ₹50 to the order amount if it is below ₹500. Return the total amount.

def delivery(amt: int) -> int:
    if amt < 500:
        return amt + 50
    return amt

print("Delivery Amount:",delivery(480))
print("Delivery Amount:",delivery(890))

# Limit Maximum Speed:
#           Change the vehicle speed to 80 if it exceeds 80. Otherwise, keep it unchanged.

def speed_limitter(speed:int) -> int:
    if speed > 80:
        return 80
    return speed

print("Speed:",speed_limitter(120))
print("Speed:",speed_limitter(60))


# IF - ELSE:

# Check Even or Odd:
#             Determine whether a given integer is even or odd.

def check_even_odd(num: int) -> str:
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

num = int(input("Enter an Integer: "))
print(f"{num} is {check_even_odd(num)}") 

print(check_even_odd(25))
print(check_even_odd(78))

# Check Pass or Fail
#             Return "Pass" if marks are 35 or above. Otherwise, return "Fail".

def result(marks:int) -> str:
    if marks < 35:
        return "Fail"
    else:
        return "Pass"

marks = int(input("Enter the Marks: "))
print(f"Marks: {marks} | Result: {result(marks)}")

print(result(30))    
print(result(90))    

# Find Greater of Two Numbers
#             Return the greater of two given numbers without using max().

def maximum_number(num1: int, num2: int) -> int:
    if num1 > num2:
        return num1
    else:
        return num2

n1 = int(input("Enter Number1: "))    
n2 = int(input("Enter Number2: "))    
print(f"Maximum Number is {maximum_number(n1, n2)} ")

print(maximum_number(42, 63))

# Find Smaller of Two Numbers
#             Return the smaller of two given numbers without using min().

def min_number(num1: int, num2: int) -> int:
    if num1 < num2:
        return num1
    else:
        return num2

n1 = int(input("Enter Number1: "))    
n2 = int(input("Enter Number2: "))    
print(f"Minimum Number is {min_number(n1, n2)} ")

print(min_number(89, 23))

# Check Equal Numbers
#             Determine whether two given numbers are equal or different.

def check_nums(num1:int, num2:int) -> str:
    if num1 == num2:
        return "Equal"
    else:
        return "Different"

print(check_nums(45, 45))    
print(check_nums(45, '45'))    

# Check Vowel or Consonant    
#             Determine whether a given English letter is a vowel or consonant.

def check_vowel(ch:str) -> str:

    if not(ch.isalpha()) or not(len(ch) == 1):
        return "Invalid Input"
    
    if ch in ['a', 'e', 'i', 'o', 'u']:
        return "Vowel"
    else:
        return "Consonant"

char = input("Enter a Character: ")
print(f"{char} is {check_vowel(char)}")

print(check_vowel('a'))
print(check_vowel('adas'))
print(check_vowel('1'))
print(check_vowel('k'))

# Check Uppercase or Lowercase
#             Determine whether a given English letter is uppercase or lowercase.

def check_upper_lower(ch: str) -> str:

    if not(ch.isalpha()) or not(len(ch) == 1):
        return "Invalid Input"

    if ch.upper() == ch:
        return f"Letter '{ch}' is in Uppercase"
    else:
        return f"Letter '{ch}' is in Lowercase"

char = input("Enter a Character: ")
print(check_upper_lower(char))

print(check_upper_lower('i'))
print(check_upper_lower('O'))
print(check_upper_lower('Anime'))
print(check_upper_lower('123'))


# Check Divisibility by Both Numbers
#             Check whether a number is divisible by both 3 and 5.

def divisiblity_test(num: int) -> str:
    if num == 0:
        return "We cannot Divide 0 from any Number"

    if num % 3 == 0 and num % 5 == 0:
        return f"Number {num} is divisible by both 3 and 5"
    else:
        return "Number isn't divisible by both."

print(divisiblity_test(45))
print(divisiblity_test(0))
print(divisiblity_test(18))

# Check Sufficient Balance
#             Determine whether a bank account has enough balance for a given withdrawal amount.

def withdrawal_transaction(amt:int) -> str:

    bankbalance = 10000

    if not(isinstance(amt, int)):
        return "Invalid Input."

    if bankbalance - amt < 0:
        return "Your didnt have enough money in your account."
    else:
        bankbalance -= amt    
        return f"Withdrawal amount: {amt} | Remaning Balance: {bankbalance}"

print(withdrawal_transaction(4500))    
print(withdrawal_transaction(11000))    
print(withdrawal_transaction('abc')) 

# Check Leap Year
#             Determine whether a given year is a leap year using conditional statements.

def check_leapyear(year: int) -> str:

    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        return f"{year} is a Leap Year."
    else:    
        return f"{year} is not a Leap Year."

print(check_leapyear(1904))


# IF-ELIF-ELSE

# Positive, Negative or Zero
#             Determine whether a number is positive, negative or zero.

def numbers_behaviour(num:int) -> str:

    if not(isinstance(num, int)):
        return "Invalid Input"
    elif num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"    
    else:
        return "Zero"

print(numbers_behaviour(10))
print(numbers_behaviour(-5))
print(numbers_behaviour(0))
print(numbers_behaviour("0"))

    

# Compare Two Numbers
#             Determine whether the first number is greater than, smaller than or equal to the second number.

def number_relation(num1:int, num2:int) -> str:

    if not(isinstance(num1, int)) or not(isinstance(num2, int)):
        return "Invalid Input"
    elif num1 > num2:
        return f"num1: {num1} is Greater than num2: {num2}"
    elif num1 < num2:
        return f"num1: {num1} is Smaller than num2: {num2}"
    else:
        return f"num1: {num1} is Equal to num2: {num2}"

print(number_relation(41,25))
print(number_relation(150,780))
print(number_relation(4,4))
print(number_relation(4,'4'))

# Classify Age Group
#             Classify a person's age as Child (0–12), Teenager (13–17), Adult (18–59) or Senior (60+).

def classify_age_group(age:int) -> str:

    if not(isinstance(age, int)) or age < 0:
        return "Invaid Input, Kindly enter a Valid Age."
    elif age in range(0, 13):  # Here in Range left side is inclusive and right side in exclusive 
        return "Child" 
    elif age in range(13, 18):
        return "Teenager" 
    elif age in range(18, 60):
        return "Adult" 
    else:
        return "Senior"

print(classify_age_group("45"))    
print(classify_age_group(10))    
print(classify_age_group(17))    
print(classify_age_group(18))    
print(classify_age_group(13))    
print(classify_age_group(65))    

# Calculate Student Grade:
#             Assign grades A, B, C, D or F based on marks using defined grading ranges.

def grade(marks:int) -> str:
    if not(isinstance(marks, int)):
        return "Enter Valid Marks."
    elif marks >= 85 and marks <= 100:
        return "Grade A" 
    elif marks in range(75, 86):
        return "Grade B" 
    elif marks in range(60, 76):
        return "Grade C" 
    elif marks in range(45, 60):
        return "Grade D" 
    elif marks in range(35, 55):
        return "Grade E"
    else:
        return "Grade F"

print(grade(90))     
print(grade(80))     
print(grade(70))    
print(grade(50))     
print(grade(40))     
print(grade(30))     
print(grade("100"))     

# Temperature Classification:
#             Classify a temperature as Cold, Warm or Hot using given temperature ranges.

# Here Its only For integer values
def temprature_analysis(temp:float) -> str:

    if temp in range(0, 5 + 1):
        return "Cold"
    elif temp in range(6, 25+1):
        return "Warm"
    else:
        return "Hot"

print(temprature_analysis(4))    
print(temprature_analysis(16))    
print(temprature_analysis(38))    

def temprature_analysis(temp:float) -> str:

    if temp <= 5 :
        return "Cold"
    elif 6 <= temp <= 25 :
        return "Warm"
    else:
        return "Hot"

print(temprature_analysis(4.5))    
print(temprature_analysis(16.2))    
print(temprature_analysis(38.5))   
# print(temprature_analysis(5.9))   For this case it may fail.


# This Solves the case which upper code didnt pass.
def temprature_analysis(temp:float) -> str:

    if 0 <= temp < 6 :
        return "Cold"
    elif temp < 25 :
        return "Warm"
    else:
        return "Hot"

print(temprature_analysis(0.1))    
print(temprature_analysis(5.9))   
print(temprature_analysis(16))    
print(temprature_analysis(38))

# Traffic Light Instructions:
#             Return "Stop", "Wait" or "Go" based on the given traffic light colour. Return "Invalid" for other colours.

def traffic_light_inst(color: str) -> str:
    color = color.lower()

    if color == "red":
        return "Stop"
    elif color == "yellow":
        return "Wait"
    elif color == "green":
        return "Go"
    else:
        return "Invalid Input."

print(traffic_light_inst("Yellow"))    
print(traffic_light_inst("RED"))    
print(traffic_light_inst("greEN"))    
print(traffic_light_inst("blue")) 

# Find Day of the Week
#             Return the corresponding weekday name for a number between 1 and 7, where 1 represents Monday.

def day_in_week(num:int) -> str:

    match num:
        case 1:
            return "Monday"
        case 2:
            return "Tuesday"
        case 3:
            return "Wednesday"
        case 4:
            return "Thursday"
        case 5:
            return "Friday"
        case 6:
            return "Saturday"
        case 7:
            return "Sunday"
        case _:
            return "Invalid Input"

print(day_in_week(4))

# Classify a Character
#             Determine whether a character is an uppercase letter, lowercase letter, digit or special character.

def classify_ch(ch:str) -> str:

    if not(ch.isalnum()):
            return "Special Character"
    elif(ch.upper() == ch):
        return "Uppercase Letter"
    elif(ch.lower() == ch):
        return "Lowercase Letter"
    elif(ch.isdigit() == ch):
        return "Digit"
    else:
        return "Invalid"

print(classify_ch('A'))    
print(classify_ch('#'))    

# Basic Calculator
#             Perform addition, subtraction, multiplication or division based on a given operator. Handle division by zero and invalid operators.

def calculator(operation:str) :
    num1 = int(input("Enter Number1: ")) 
    num2 = int(input("Enter Number2: ")) 

    match operation:
        case '+':
            return num1 + num2
        case '-':
            return num1 - num2
        case '*':
            return num1 * num2
        case '/':
            if (num1 == 0 or num2 == 0):
                return "Error, You Tries to Divide by or divide Zero." 
            return num1 / num2
        case _:
            return "Invalid Operation"
        
print(calculator('/'))        

# FizzBuzz for a Number
#             Return "FizzBuzz" if a number is divisible by both 3 and 5, "Fizz" for only 3, "Buzz" for only 5, or the number as a string otherwise.

def fizzbuzz(num:int) -> str:

    if num % 3 == 0 and num % 5 == 0:
        return "FizzBuzz"
    elif num % 3 == 0:
        return "Fizz"
    elif num % 5 == 0:
        return "Buzz"
    else:
        return str(num)

print(fizzbuzz(15))    
print(fizzbuzz(5))    
print(fizzbuzz(9))    
print(fizzbuzz(8))    


# NESTED if else

# Positive Even or Odd
#             First check whether a number is positive. If it is positive, determine whether it is even or odd. Otherwise, return "Not Positive".

def number__behaviour(num:int) -> str:

    if num > 0:

        if num % 2 == 0:
            return "Positive Even Number"
        else:
            return "Positive Odd Number"
    else:
        return "Not Positive"

num = int(input("ENTER A NUMBER: "))
print(number__behaviour(num))        
print(number__behaviour(40))        

# Find Largest of Three Numbers
#             Find the largest of three given numbers using nested conditions without using max().

def largest(num1:int, num2:int, num3:int) -> int:

    if num1 > num2 and num2 < num3: 
        if num1 > num3:
            return num1
        else:
            return num3
    else:
        if num2 > num3:
            return num2
        else:
            return num3 

print(largest(20,50,40))     

# Find Smallest of Three Numbers
#             Find the smallest of three given numbers using nested conditions without using min().

def smallest(num1:int, num2:int, num3:int) -> int:

    if num1 < num2 and num2 > num3: 
        if num1 < num3:
            return num1
        else:
            return num3
    else:
        if num2 < num3:
            return num2
        else:
            return num3 

print(smallest(20,50,40))

# Driving Licence Eligibility
#             First check whether a person's age is at least 18. If eligible by age, check whether the person has passed the driving test.

def drivers_eligibility(age:int, test:str) -> str:
    test = test.lower()
    if age >= 18:
        if test in ("pass", "yes", "succeed"):
            return "Succeed Drivers Exam."
        else:
            return "Failed Drivers Exam."
    else:
        return "Candidate under age."

print(drivers_eligibility(19, 'yes'))
print(drivers_eligibility(19, 'no'))
print(drivers_eligibility(17, 'no'))

# Login Validation
#             First check whether the username is correct. If it is correct, check whether the password is correct. Return the appropriate login status.

username = "abcde123"
password = "Pass@123"

def login(uname:str, passs:str) -> str:

    if uname in (None, ""):
        return "Enter Valid username."
    elif uname == username:
        if passs in (None, ""):
            return "Enter Valid Password." 
        elif passs == password:
            return  "Login Successfull"
        else:
            return "Incorrect Password"
    else:
        return "Username not in Database."    

print(login("abcde123", "Pass@123"))        
print(login("abcde123", "Pass@1234"))        
print(login("abc123", "Pass@123"))        
print(login("", "Pass@123"))        
print(login("abcde123", ""))        


# ATM Withdrawal Validation
#             First check whether the withdrawal amount is positive. Then check whether the account has sufficient balance before approving the withdrawal.

def withdrawl(amt:int) -> str:
    balance = 10000
    if amt > 0:
        if balance - amt >= 0:
            return f"Withdrawl: {amt} | Remaning Balance: {balance - amt}"
        else:
            return "Your Account Didnt have Enough Balance to complete this Withdrawl."
    else:
        return "Kindly Enter Correct Amount."

amt_withdraw = int(input("Enter the amount you want to withdraw: "))
print(withdrawl(amt_withdraw))    

# Exam Eligibility
#             First check whether attendance is at least 75%. If eligible, check whether assignment marks are at least 40.

def exam_decision(attendence:int, marks:int) -> str:
    if attendence >= 75:
        if marks >= 40:
            return "You can give Exam."
        else:
            return "'You didnt scored well in assignment, \nHence yo are not allowed for the exam.'"
    else:
        return "Your attendence is low."

print(exam_decision(80, 70))        
print(exam_decision(60, 80))        
print(exam_decision(75, 35))        

# Scholarship Eligibility
#             First check whether marks are at least 80. If eligible, check whether the annual family income is below ₹3,00,000.

def scholarship_eligiblity(marks:int, annual_income:int) -> str:

    if marks >= 80:

        if annual_income < 300000:
            return "Congrats, You got he Scholarship."
        else:
            return "Sorry! Your Annual Family Income didnt fit in scholarship Criteria."
    else:
        return "You didnt have enough marks to avail scholarship"

print(scholarship_eligiblity(85, 250000))        
print(scholarship_eligiblity(85, 450000))        
print(scholarship_eligiblity(75, 250000))        

# Membership Discount
#             First check whether a customer is a member. If the customer is a member, apply a 20% discount for purchases of ₹2,000 or above and 10% otherwise. Non-members receive no discount.

def discount(member:str ,amt:int) -> int:
    member = member.lower()
    if member in ("yes", "y", "member"):
        if amt >= 2000:
            return amt * 0.8
        else:
            return amt * 0.9
    else:
        return amt

print(f"Amount Payable: {discount("y", 4500)}")         
print(f"Amount Payable: {discount("y", 500)}")         
print(f"Amount Payable: {discount("n", 1500)}")         

# Validate and Classify Triangle
#             First check whether three given side lengths form a valid triangle. If valid, classify it as equilateral, isosceles or scalene.


def define_triangle(s1:int, s2:int, s3:int) -> str:
    if s1 == s2:
        if s3 == s1:
            return "Equilateral" 
        else:
            return "Isosceles"
    else:
        return "Scalene"    

print(define_triangle(3,3,3))
print(define_triangle(3,3,5))
print(define_triangle(3,7,5))
