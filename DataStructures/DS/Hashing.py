"""
Hashing: It is a Technique not a DataStructure.
    - HashTable  : stores in (key:value) pairs (dict)
    - Hash Function: Convert Data ----> Numbers
"""

def store_email(email):
    email_data = []

    for item in email:
        username, domain = item.split('@')
        data = {
            "username": username,
            "domain":  domain
        }
        email_data.append(data)
    
    return email_data  

email = ["sam@gmail.com", "ravi@gmail.com", "remo@gmail.com", "david@gmail.com"]
print(store_email(email))

# Two Sum:

def two_sum(nums, target):
    two_sum = {}
    for i, num in enumerate(nums):
        compliment = target - num

        if compliment in two_sum:
            return print(f"Index: {[two_sum[compliment], i]} | Value: {[nums[two_sum[compliment]], nums[i]]}")

        two_sum[num] = i

    return []

nums = [9, 8, 5, 3, 6, 4, 1, 2]
print(two_sum(nums, 11))  
