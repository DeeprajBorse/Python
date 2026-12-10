"""
CHECKING DUPLICATES:
"""
num = [1, 2, 5, 7, 9, 1, 9, 1, 5, 14, 12, 36, 71]

hashset = set()

for n in num:
    if( n in hashset):
        print(False)
        hashset.add(n)
    else:
        print(True)
        hashset.add(n)


s_num = set(num)
if(len(s_num) == len(num)):
    print("No Duplicates")
else:
    print("Duplicates Found")          

# TWO SUM:

nums = [2, 6, 11, 15, 7, 9, 1, 5, 14, 12, 36, 71]
target = 9

# Brute Force Approach:
for i in range (len(nums)):
    for j in range(i + 1, len(nums)):
        if(nums[i] + nums[j] == target):
            print([i, j])
            break


for n in nums:
    complement = target - n
    if complement in nums:
        print([nums.index(n), nums.index(complement)])
        break


# Anagrams:

anagrams = ['ate', 'eat', 'tan', 'tea', 'ant', 'cat']

groups = {}

for a in anagrams:
    key = ''.join(sorted(a))

    if key not in groups:
        groups[key] = []
    groups[key].append(a)
    
result = list(groups.values())
print(groups.keys())
print(result)            
