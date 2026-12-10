# LAMBDA FUNCTIONS: It is used to create own custom logic

# FIRST MAKE IT AS UNIQUE LIST THEN APPLY LAMBDA FUNCTION TO FIND EVEN VALUES BETWEEN THEM
nums = [14, 17, 12, 16, 4, 13, 9, 8, 14, 4]

def my_solution(nums):
    check = set()

    for num in nums:
        if num not in check:
            check.add(num)

    even = filter(lambda x: x%2 == 0 , check)  
    return list(even)

print(my_solution(nums))   

# SIMPLE LAMBDA EXPRESSION
ans = lambda x: x*5
print(ans(5))

check = lambda i: i in 'Python'
print(check('n'))

# Transformation
city = [" MumBai ", "  PUNE ", "bANGlOrE", "nASHIK ", " Hydrabad"]
result = list(map(lambda x: x.strip().lower(), city)) 
print(sorted(result))

"""
COMPREHENSIONS:
SYNTAX:
    new_list = [
        # Data Transformation
        # For Loop
        # Data Cleaning
    ]
"""

prices = [200, 410, 750, 125, 520, 420, 100]

disc_price = [
    price * 0.2
    for price in prices
    if price > 250
]
print(disc_price)

names =["AanCHal", " Anaya ", " ALEX ", "MaRIa", "zara  ", "ArviND", "AREN ", "Mikasa", "David", "Baraa"]

new_names = [
    name.lower().split()
    for name in names
    if(not(name.startswith(' ') ))
]
print(new_names)

"""
NOTE: 
    - List are Ordered
    - List are Duplicate
    - List are Indexed
    - List are Mutable(Changable)
"""
