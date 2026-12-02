"""
WHILE LOOP:
    - IT REPEATS A BLOCK OFCODE AGAIN AND AGAIN UNTIL IT MEETS ITS CONDITION.
    - THIS LOOP DIDNT HAVE ANY PREDEFINE CONDITION OR PREDEFINED SEQUENCE, IT ITERATED ON IT OWN, UNTIL IT MEETS ITS BREAK POINT.

    - Two Types:
        - while (condition): - It executes until the condition is true.
        - while True: - Here it must have some if statements along with break to stop the loop,
                        Or else it will iterate infinitely 
"""

# while (condition):
i = 1
while i <= 5:
    print(f"Counter: {i}")
    i += 1

# while True:

while True:
    answer = input("Do You want to Agree: (yes/no) ").lower()
    if(answer == 'yes'):
        break
print("Thank You!")    

"""
     Same question with condition: 
        - User only has 3 attempts
        - 'yes' : "Glad we are on Same Page"
        - "3 Strikes, You are out"
""" 

attempt = 1
while attempt <=3:
    answer = input("Do You Agree: (Yes/No)").lower()
    if(answer == 'yes'):
        print("Glad we are on Same Page")
        break
    attempt += 1   
else:
    print("3 Strikes, You are out")        


"""
FIBONACCI SERIES: 
"""
number1 = 0
number2 = 1
fibo_list = []

while number1 <= 30:
    fibo_list.append(number1)

    next_num = number1 + number2
    number1 = number2
    number2 = next_num
print(fibo_list)    

"""
ARMSTRONG NUMBER:
"""

num = 1
armstrong_list = []

while num <= 1000:

    # Finding the length of the number to for giving power ('^')
    length = len(str(num))
    # Storing the number into temporary variable 
    temp = num  
    total = 0

    # Extracting each digit and adding it with power to its total
    while temp > 0:
        digit = temp % 10
        total += digit ** length
        temp //= 10

    # Checking if the total is Equal to the  actual Number
    if(num == total):
        armstrong_list.append(num)

    # Iteration
    num += 1       
print(armstrong_list)    

# Checking The Number given is an Fibonacci or not

fibo_num =int(input("Enter a Number: "))
def  fibonacci(fibo_num):
    if fibo_num < 0:
        return "False"
    if fibo_num in (0, 1):
        return True

    first = 0
    second = 1
    while second < fibo_num:
        first, second = second, first + second
    return second == fibo_num     

answer = fibonacci(fibo_num)
if(answer):
    print(f"{fibo_num} is in Fibonacci Series.")
else:    
    print(f"{fibo_num} is Not in Fibonacci Series.")

# Checking The Number given is an Armstrong or not

number = int(input("Enter a Number: "))

length = len(str(number))

temp = number
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** length
    temp //= 10

if(total == number):
    print(f"{number} Is an Armstrong Numeber")
else:    
    print(f"{number} Is Not an Armstrong Numeber")