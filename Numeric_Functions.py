import math;
import random;
# WORKING WITH NUMBERS

num1 = 50  # Integer
num2 = 3.15  # Float
num3 = 3 + 5j # Complex

# type(): It returns the type of the variable
print(type(num1))
print(type(num2))
print(type(num3))

# int(): It converts any compatible value into Integer
a1 = int(num2)
# a2 = int(num3)  We cannot perform this because int object should be a real number or string
print(type(a1))

# float():It converts any compatible value into Flaot.
b1 = float(num1)
#b2 = float(num3)  We cannot perform this because float object should be a real number or string
print(type(b1))

# complex(): It Creats a Complec Number With Real and Imaginary Part.
real = 45
img = 1

c = complex(real,img)
print(f"{c} is {type(c)}")

c2 = complex(num1)
c3 = complex(num2)
print(f"{c2} is {type(c2)}")
print(f"{c3} is {type(c3)}")

print("-" * 30)

"""
MATH OPERATOR
+, -, *, /, //(FLOOR DIVISION), %(MODOLUS), **(EXPONENT)

SHORT-HAND: 
    num = num + 2 -- Normal
    num += 2 -- Short-Hand  
    
    Same for all Other Operators
"""
num = 15
# num = num + 10
num += 10
print(num)

print(f"{num // 2}") # Floor Division

print(f"{num % 7}")  # 7 / 4 Here Remainder is 4 

print("-" * 30)
"""
ROUNDING:
    - abs( value ): It returns a Absolute(non-negative) Number.
    - math.floor(): Rounds the Number Down to floor.
    - math.ceil() : Rounds the Number Up to the Ceiling.
    - round(): Rounds the Number to the nearest Whole Number, Up or Down depending on whats Closer.

    NOTE: Bankers Rounding: 
        If it Ties to ( .5 ) then go to the nearest even Whole Number.

    round() Is also used to trim the numbers after decimal points 
    - math.trunc(): It Eliminates all the Digit After Decimal Point       
"""
print(2 - 10)
print(f"Absolute: {abs(2 - 10)}")

number = 35.56893253

print(f"Floor value of {number} is {math.floor(number)}")
print(f"Ceiling value of {number} is {math.ceil(number)}")

print(f"Rounding value of {number} is {round(number)}")
print(f"Rounding value of {number} is {round(number, 2)}")
print(f"Rounding value of {number} is {round(number, 1)}")


print(math.trunc(number))

"""
ADVANCE MATHS 
    - math.sqrt()
    - math.sin()
    - math.cos()
    - math.log()
"""

sq = 69
print(f"SquareRoot Of {sq} is {round(math.sqrt(sq),2)}")

"""
RANDOM:
    import random;

    - random() : Genrate a random float Between 0 - 1.
    random.random()
    - randint( start,end ): Generates a random Integer number between the start and the end, Including Both.
    random.randint(s,e)
"""

print(f"Random Number is {round(random.random(), 5)}")

print(f"Random between 1 - 10 is {random.randint(1,10)}")

"""
TASK:
    Generate a random int between 1 to 100 and check whether its even or odd.
"""
num = random.randint(1, 100)

if(num % 2 == 0):
    print(f"{num} is Even")
else:    
    print(f"{num} is Odd")


"""
VALIDATE:
    - is_integer(): It checks whether a float has a non decimal part a whole number.
        eg: 7.0 Its Integer
    - isinstance( value, type ) : Checks the value belongs to certain type.   
"""

num = 7.0
print(num.is_integer())

print(isinstance(num, str))