"""
1. Binary-to-Decimal & Set-Bit Counter

Given a binary string (e.g., "101101"), validate using a loop that it contains only '0' and '1', convert it to a decimal integer without using int(s, 2), and count the total number of '1' bits.
"""

def convert_binary(binary: str) -> int:

    deci = 0
    # if binary.__contains__('0', '1'):
    #     return "Kindly Send a Valid Binary String."
    demo = int(binary)
    for i in range(0, len(binary)):
        deci = deci + (demo % 10 * (2 ** i)) 
        demo //= 10

    return deci

binary = input("Enter a Binary Number: ")
result = (convert_binary(binary))
print(f"The Decimal of {binary} is {result}")

# EASIEST WAY:

# Convert Binary to Decimal
decimal_num = int(binary, 2)
print(decimal_num)

# Convert Decimal to Binary
num = 10
print(bin(num)[2:])

"""
Automorphic Number Checker

Given a positive integer 'n', compute n^2 and use a while loop (comparing digits from right to left without string conversion) to check whether 'n' appears at the trailing end of n^2 (e.g., 25^2 = 625 --> True, 76^2 = 5776 --> True).
"""  

def is_automorphic(num):
    square = num * num
    while num > 0:
        if num%10 != square % 10:
            return False

        num //= 10
        square //= 10
    return True
    

num = int(input("Enter a Digit: "))
result = is_automorphic(num)
print(f"{num}^2 = {num ** 2} --> {result}")

# Using String:

def is_automorphic_str(num: int) -> bool:

    square = num ** 2
    if str(square).endswith(str(num)):
        return True

    return False

print(is_automorphic_str(76))
print(is_automorphic_str(12))

"""
Best Time to Buy and Sell Stock (Single Pass)

Given a list of daily stock prices, use a single for loop to find the maximum profit achievable from one buy followed by one sell on a later day, returning 0 if no profit is possible.
"""
# TIME COMPLEXITY: O(n)
# SPACE COMPLEXITY: O(1)  

def stock_exchange(prices: list) :
    min_rate = prices[0]
    buy_day = 1
    min_day = 1

    sell_day = 1
    max_profit = 0

    for i in range(1, len(prices)):
        if min_rate > prices[i]:
            min_rate = prices[i]
            min_day = i + 1
        elif max_profit < prices[i] - min_rate:
            max_profit = prices[i] - min_rate
            buy_day = min_day 
            sell_day = i + 1
        else:
            continue
    return f"Day{buy_day} Stock Purchased.\nDay{sell_day} Stock Selled.\nProfit: {max_profit - min_rate}"        

print(stock_exchange([8, 7, 4, 6, 2, 6, 9, 3, 1]))


# Easy Way:

def stock(prices):
    min_rate = prices[0]
    max_profit = 0
    for price in prices:
        if min_rate > price:
            min_rate = price
        elif max_profit < price - min_rate:
            max_profit = price - min_rate

    return max_profit

print(stock([7,5,9,3,1,4,6,2]))

"""
Consecutive Duplicate Limiter

Given a list of integers and an integer k >= 1, use a loop to build a new list where no number appears more than k times consecutively (e.g., [1, 1, 1, 2, 2, 3] with k = 2 becomes [1, 1, 2, 2, 3]).
"""
# TIME COMPLEXITY: O(n)
# SPACE COMPLEXITY: O(n)

def duplicate_limiter(numbers, k):
    new_list = [numbers[0]]
    count = 1
    if not numbers:
        return []
    
    if not(k >= 1):
        return None 

    for i in range(1, len(numbers)):

        if numbers[i] == numbers[i - 1]:
            count += 1
        else:
            count = 1

        if count <= k:
            new_list.append(numbers[i])        


    return new_list

print(duplicate_limiter([1,1,1,2,5,3,3,3,4,2,2], 2))  

"""
Hollow Diamond Pattern

Given an odd integer n >= 3, use nested loops to print a symmetric hollow diamond of height n using * for the perimeter and spaces for the interior.
"""