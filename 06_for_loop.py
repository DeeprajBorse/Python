# For Loop: IT Iterates a Piece of code until it meets its condition
# for loop contains Predefined Condition it executes until it meets that condtion.

scores = [101, 102, 91, 20, 35]
total_score = 0

for score in scores:
    total_score += score 
    print(f"Current Total: {total_score}")
print(f"Final Total Score: {total_score}")    

# Clean the Up the data from the from the following files and make sure all file are in .csv format
print('-'*30)

files = ['Report.csv', 'DATA.csv', 'final.TXT']

for file in files:
    file = file.lower().replace('.txt', '.csv')
    print(file)

print('-'*30)

for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")

print('-'*30)

"""
*
* *
* * *
* * * *
* * * * *
* * * * * *
"""
for i in range(7):
    for j in range(i):
        print('* ', end='')
    print()    

"""
*  *  *  *  *  *  
*  *  *  *  *  
*  *  *  *  
*  *  *  
*  *  
*       
"""        
print("-" * 30)

for i in range(7):
    for j in range(7, i+1, -1):
        print("* ", end="")
    print()
    
print("-" * 30)

"""          
          * 
        * * 
      * * * 
    * * * * 
  * * * * * 
* * * * * * 
"""
for i in range(7):
    for space in range(6, i, -1):
        print("  ", end="")  
    for star in range(i):
        print("* ", end="")    
    print()

print("-" * 30)

"""
* * * * * * 
  * * * * * 
    * * * * 
      * * * 
        * * 
          * 
"""
for i in range(6):
    for space in range(i):
        print("  ", end="")
    for star in range (6, i, -1):
        print("* ", end="")
    print()

"""
names = ['john', 'sam', '', 'alex']
break at: ''
and use continue at ''
"""

names = ['john', 'sam', '', 'alex']

for name in names:
    if(name == ''):
        print("Empty Name Value Found")
        break
    print(name)

print("-"* 30)

for name in names:
    if(name == ''):
        print("Empty Name Value Found")
        continue
    print(name)    

print("-"* 30)
"""
TASK: 
    Loop through the list of days and print only working days by skipping weekends. 
"""

days = ['Mon', 'Wed', 'Sun', 'Tue', 'Fri']

for day in days:
    if(day in ['Sun', 'Sat']):
        continue
    print(day)

print("-"* 30)

# for : else

items = [1, 3, 4, 7]

for item in items:
    if(item % 2 == 0):
        print("Even Numbers Found")
        break
else:  
    print("All Numbers are ODD")  

items = [1, 3, 5, 7, 9]

for item in items:
    if(item % 2 == 0):
        print("Even Numbers Found")
        break
else:  
    print("All Numbers are ODD")     

print("-"* 30)

# Check Missing Names in List
names = ['John', 'Alex', None, 'Sam']

for name in names:
    if(name is None):
        print("Missing Name Found")
        break
else:
    print("There is no Missing name in List")   

print("-"* 30)

colors = ['red', 'blue', 'green']
sizes = ['L', 'M', 'S']

for color in colors:
    for size in sizes:
        print(f"{color} - Size: {size}  |  ", end="")
    print() 

print("-" * 30)

tables = ['customers', 'orders']
columns = ['id', 'name']

# SQL Query Generation
for table in tables:
    for column in columns:
        print(f"SELECT COUNT(*) FROM {table} WHERE {column} IS NULL")

print("-" * 30)

years = [2026, 2027]
months = ['Jan', 'Feb']
days = range(1, 29)

for year in years:
    for month in months:
        for day in days:
            print(f"Report_{year}_{month}_{day}.csv")

"""
Scan the Emails and bolck the unsafe data from entering System.
"""            

emails = {
    'jason@gmail.com',
    'simran@gmail.com',
    'DROP TABLE Users;',
    'maria@gmail.com'
}

for  email in emails:
    if(email.endswith(';')):
        print(f"Unsafe Email Found: {email}")
        break
else:
    print("All Emails are Safe")        