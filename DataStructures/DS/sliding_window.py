# Sliding Window Technique

def best_chocolate(prices, window_size):
    current_total = sum(prices[:window_size])
    best_window = current_total

    print(f"Window 1: {prices[:window_size]}, Total: {current_total}")

    for i in range(window_size, len(prices)):
        left_chocolate = prices[i - window_size]
        right_chocolate = prices[i]

        current_total = current_total - left_chocolate + right_chocolate

        window = prices[i - window_size + 1:i + 1]
        print(f"Window {i - window_size + 2}: {window}, Total: {current_total}")

        best_window = max(best_window, current_total)

    return best_window    

chocolate = [2, 3, 7, 5, 1, 6, 2, 9, 4, 7] 
answer = best_chocolate(chocolate, 3)
print(f"Best Chocolate Total: {answer}")  

# Given a string s, find the length of the longest substring without repeating characters.
# eg: aabbsilasggab

# SLIDING WINDOW TECHNIQUE
def longest_substring_sliding_window(s: str) -> int:
    char_set = {}
    left = 0
    max_length = 0

    for right, char in enumerate(s):

        if char in char_set and char_set[char] >= left:
            left = char_set[char] + 1

        char_set[char] = right   
        max_length = max(max_length, right - left + 1)

    return max_length

result = longest_substring_sliding_window("aabbsilasggab")
print(f"Longest Substring Length: {result}")


# Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

def two_sum(nums, target):
    twosum = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in twosum:
            return [twosum[complement], i]

        twosum[num] = i  # Store the index of the current number

    return []

nums = [2, 7, 11, 15, 12, 13, 9]
check_result = two_sum(nums, 21)
print(f"Two Sum Indices: {check_result}")  

# SLIDING WINDOW TECHNIQUE0


def max_amt(prices, window_size):
    current_total = sum(prices[:window_size])
    best_total = current_total
    print(f"Window 1: {prices[:window_size]}, Total: {current_total}")
    for i in range(window_size, len(prices)):
        left_chocolate = prices[i - window_size]
        right_chocolate = prices[i]

        current_total = current_total - left_chocolate + right_chocolate

        window = prices[i - window_size +1: i + 1]
        print(f"Window {i - window_size + 2}: {window}, Total: {current_total}")
        
        best_total = max(best_total, current_total)
        
    return best_total 
    #     if current_total > best_total:
    #         best_total = current_total

    # return best_total 

prices = [2, 3, 7, 5, 1, 6, 2, 9, 4, 7, 6, 5, 9, 8] 
result = max_amt(prices, 3)
print(f"Max Total Amount: {result}")  
 
