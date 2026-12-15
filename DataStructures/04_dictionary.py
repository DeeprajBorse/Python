"""
DICTIONARY: It stores the value in key value pairs. {"key":value}
    It is a collection of multiple and related Information.
- dict are Ordered.
- dict |-----> Keys Must be Unique. It contains ost recent Value
       |-----> Values allow Duplicate.
- dict is NOT INDEXED. They are 'keyed'. 
    means it can be accesses using keys, not index.
- dict are mutable.     

NOTE: It is Just Like a Structure in C/C++.
"""

# Accessing.
data = {"Name": "Ramsy", "Age": 24, "City": "NYC", "Role": "AI Engineer"}
print(data['Name'])

# We can use this to access the value we fetch a key which isnt in the dictionary then it will show the error.
# print(data["Email"]) 

# So rather that using this approach we use:'get()'
# .get(): It returns the value safely, give None or an Default Value if the key is missing.

print("Name:",data.get("Name"))
print("Age:",data.get("Age"))
print("Email:",data.get("Email"))
print("Mobile:",data.get("Mobile", "N/A"))

print(f"{data.get("Name")} is {data.get("Age")} Years Old, Living in {data.get("City")} and is a {data.get("Role")}. \nContact: Email: {data.get("Email")} | Mobile: {data.get("Mobile", "N/A")} ")

# ----------------------- View Objects -----------------------

data = {"Name": "Ramzy", "Age": 24, "City": "NYC", "Role": "AI Engineer"}

# .keys(): returns all the keys in the dictionary inside a List.
print(data.keys())

# .values(): returns all the values in the dictionary inside a List.
print(data.values())

# .items(): reurns all the values in dict. It returns the value in '(key, value)' Pair.
print(data.items())

# Not a Clean Way.
for v in data:
    print(v, data[v])

# Clean Way
for key,value in data.items():
    print(key, value)    
# -------------------------------- INSERTION | UPDATION | DELETION ---------------------------------------

# ADD: (Assign key) Updates the value if the key exists or inserts a new key value pair if it doesn't exist.

data = {"Name": "Ramzy", "Age": 24, "City": "NYC", "Role": "AI Engineer"}
data["Name"] = "Sophia"

data["Email:"] = "sophia@gmail.com"
print(data)

# UPDATE: adds new key and updates existing ones using another dict. (.update({----||----}))

data = {"Name": "Ramzy", "Age": 24, "City": "NYC", "Role": "AI Engineer"}
print("Old:", data)
data.update({"Name":"Neil", "Age":30, "City":"Boston", "Email": "neil@gmail.com"})
print("Updated:",data)

# REMOVE: 

# .pop(key): remove a key from the dictionary and returns only value. 

# .pop(key, df value): If Key isnt present in dict so we can pass a default value for that. If we didnt Provide default value and key didnt exist then it will give us an ERROR.

# .pop(): If we only did this it will return an ERROR because py is expecting an argument. So for deleting the last element we will use '.popitem()'.


data = {"Name": "Ramzy", "Age": 24, "City": "NYC", "Role": "AI Engineer"}
# print(data.pop())
print("Popped Element:",data.pop("City"))
print("Popped Element:",data.pop("Email", "Key Not Exist"))
print("New Data:",data)

# .popitem(): Returns and delete the last pair of dictionary.

data = {"Name": "Ramzy", "Age": 24, "City": "NYC", "Role": "AI Engineer"}
print("Popped Item:", data.popitem())


# ---------------------------- CREATION ---------------------
# Creation:

# .fromkeys(): Builds a new dictionary where all keys get the same default value.
# We do this when we didnt know the values present inside the dictionary.

user = dict.fromkeys(["id","age","name","city"], None)
print(user)

user["id"] = 1001
user["age"] = 30
user.update({"name":"Samuel", "city":"NYC"})
print(user)

# CHALLENGE:
users = {"id": 1, "name":"John", "age":30, "city":"Berlin"}

new = {
    key: value.upper()
    for key, value in users.items()
    if isinstance(value, str)
}
print(new)