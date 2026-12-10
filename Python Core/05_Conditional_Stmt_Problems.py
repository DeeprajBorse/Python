"""
1. Password Strength Tier Checker

Given a string password, check its length and character composition (uppercase, lowercase, digit, special character) using conditional statements and classify it as Weak, Moderate, or Strong (e.g., length < 8 is always Weak; >= 8 with 2–3 character types is Moderate; >= 10 with all 4 types is Strong).
"""


def check_password(password):
    if len(password) < 8:
        return "Weak Password"
    elif (len(password) >= 8 and 
          any(p.isupper() for p in password) and
          any(p.islower() for p in password) and
          any(p.isdigit() for p in password) and
          any(not p.isalnum() for p in password)):
        return "Strong Password"
    else:
        return "Moderate Password"

password = input("Enter a Password: ")
print(check_password(password))    

"""
2. Century & Leap Year Classifier

Given an integer year y > 0, determine which century it belongs to (e.g., 1900 is 19th century, 1901 is 20th century), whether it is a century year (divisible by 100), and whether it is a leap year.
"""

year = int(input("Enter the Year: "))


def check_year(year):  

    def check_leap_year(year):

        if (year % 4 ==0 and year%100 != 0 ) or year % 400 == 0:
            return True
        else:
            return False  

    century = (year + 99) // 100

    is_century_year = year % 100 == 0

    if (is_century_year and check_leap_year(year)):
        return f"{year} is in {century} Century, Its a Century Year and A Leap Year."
    elif (is_century_year and not(check_leap_year(year))):
        return f"{year} is in {century} Century, Its a Century Year but Not a Leap Year."
    elif (not(is_century_year) and (check_leap_year(year))):
        return f"{year} is in {century} Century, Its not a Century Year but A Leap Year."
    else:
        return f"{year} is in {century} Century, Its not a Century Year and Leap Year."
    


print(check_year(year))    

"""
3. E-Commerce Shipping & Discount Engine

Given order_total, is_prime_member (boolean), and region ("local", "national", "international"), compute the final payable amount: apply tiered cart discounts (10% over 2000, 15% over 5000), waive local/national shipping for Prime members or orders over 1500, and apply international shipping (500 standard, 300 for Prime).
"""

def calculate_payable(order_amt, is_prime_member, region):

    if(order_amt >= 5000):
        disc_amt = order_amt * 0.85
    elif disc_amt >= 2000:
        disc_amt = order_amt * 0.90
    else:
        disc_amt = order_amt

    region = region.strip().lower()
    if (region in ('local', 'national', 'l', 'r')):
        if (is_prime_member or order_amt > 1500):
            shipping_fee = 0
        else:
            shipping_fee = 100
    elif region in ('international', 'i'):
        shipping_fee = 300 if is_prime_member else 500     
    else:
        raise ValueError("Invalid Input")               

    return disc_amt + shipping_fee

order_total = float(input("Enter the Order Total: "))
Is_Prime_Member =input("Have Prime Membership: ").lower().strip() == 'yes'
region = input("Enter your Region:\nEnter 'l' for Local \nEnter 'n' for National\nEnter 'i' for International ").lower()    

final_amount = calculate_payable(order_total, Is_Prime_Member, region)
print(f"Final Payable Amount: {final_amount:.2f}")

"""
4. Point-in-Rectangle & Boundary Classifier

Given a rectangle defined by bottom-left (x1, y1) and top-right (x2, y2) and a test point (px, py), validate that x1 < x2 and y1 < y2, then classify the point as Strictly Inside, On Corner, On Edge, or Outside.
"""

def classify_point(x1:float, y1:float, x2:float, y2:float, px:float, py:float) -> str:

    # Check if its valid rectange or not
    if not((x1 < x2) and (y1 < y2)):
        return "Invalid Rectangle"

    # check if it s outside the the rectangle
    if( px < x1 or px > x2 or py < y1 or py > y2):
        return "Outside Rectangle"

    # Checking Whether its inside the rectangle
    if (x1 < px < x2 and y1 < py < y2):
        return "Strictly Inside"

    on_vertical_edge = (px == x1 or px == x2)
    on_horizontal_edge = (py == y1 or py == y2)

    if on_vertical_edge and on_horizontal_edge:
        return "On Corner"

    return "On Edge"

print(classify_point(1, 1, 5, 4, 3, 2.5))  # Strictlt Inside
print(classify_point(1, 1, 5, 4, 1, 4))    # On Corner
print(classify_point(1, 1, 5, 4, 5, 2))    # On Edge
print(classify_point(1, 1, 5, 4, 6, 3))    # Outside
print(classify_point(5, 4, 1, 1, 3, 2))    # Invalid Rectangle


"""
3. BMI & Blood Pressure Risk Matrix

Given bmi and (systolic, diastolic) blood pressure readings, classify BMI (Underweight, Normal, Overweight, Obese) and BP (Normal, Elevated, Stage 1, Stage 2), then output an overall alert level (Low, Moderate, High, Critical) based on their combined severity.
"""

def classify_bmi_bp(bmi: float, systolic:int , diastolic:int) -> tuple[str, str, str]:

    if (systolic >= 140 or diastolic >= 90):
        bp_status = "Stage 2"
    elif(systolic >= 130 or diastolic >= 80):
        bp_status = "Stage 1"
    elif(120 <= systolic <= 129 and diastolic <= 80):
        bp_status = "Elevated"
    else:
        bp_status = "Normal"

    if bmi < 18.5:
        bmi_status = "Underweight"
    elif 18.5 <= bmi < 25:
        bmi_status = "Normal"  
    elif 25 <= bmi < 30:
        bmi_status = "Overweight" 
    else:
        bmi_status = "Obese"         

    if bp_status == "Stage 2" or (bmi_status == "Obese" and bp_status == "Stage 1"):
        alert = "Critical"
    elif bp_status == "Stage 1" or bmi_status == "Obese":
        alert = "High"
    elif bp_status == "Elevated" or bmi_status in ("Underweight", "Overweight"):
        alert = "Moderate"
    else:
        alert = "Low" 

    return bp_status, bmi_status, alert   

bmi_val, sys_val, dia_val = input("Enter the Report Values: ").split() 

bp_status, bmi_status, alert_level = classify_bmi_bp(float(bmi_val), int(sys_val), int(dia_val))
print(f"BMI: {bmi_status} | BP: {bp_status} | Alert Level: {alert_level}")

"""
6. Airline Baggage Allowance & Fee Calculator

Given cabin_class ("economy", "business", "first"), bag_weight_kg, and is_frequent_flyer (boolean), enforce class-specific free limits (20 kg, 30 kg, 40 kg), add +5 kg for frequent flyers, reject bags over 50 kg as "Oversized Cargo", and compute tiered per-kg overweight fees.
"""

# Normal Way (Traditional Conditionals) O(1)

def baggage_allowance(cabin_class: str, bag_weight_kg: float, isfrequent_flyer: bool) -> str:
    cabin_class = cabin_class.strip().lower()

    # Checking if Invalid Data Exists
    if cabin_class not in ("economy", "business", "first") or bag_weight_kg <= 0:
        return "Invalid Input"

    # Checking the the Oversized Cargo
    if bag_weight_kg > 50:
        return "Oversized Cargo (Rejected - Exceeds 50 kg max weight)"

    # Setting up Luggage allowence
    if cabin_class == "economy":
        allowed = 20 + (5 if isfrequent_flyer else 0)
    elif cabin_class == "business":
        allowed = 30 + (5 if isfrequent_flyer else 0)
    else:
        allowed = 40 + (5 if isfrequent_flyer else 0)
    
    # Calculate Status, Excess, Fees 

    if bag_weight_kg <= allowed:
        status = "Accepted"
        excess = 0
        overweight_fees = 0
    else:
        status = "Overweight"
        excess = bag_weight_kg - allowed
        if excess > 5:
            overweight_fees = (5 * 400) + ((excess - 5) * 700)      
        else:
            overweight_fees = 5 * excess

    return f"Status: {status} | Allowed: {allowed}kg | Excess: {excess}kg | Overweight_fee: {overweight_fees}"

print(baggage_allowance("economy", 51, False))  

"""
7. Three-Point Geometry & Triangle Angle Classifier

Given three 2D points (x1, y1), (x2, y2), and (x3, y3), use conditional logic (avoiding division by zero for vertical lines) to determine if any two points are Coincident, if all three are Collinear, or if they form an Acute, Right, or Obtuse triangle.
"""
def classify_three_pts(x1:float, y1:float, x2:float, y2:float, x3:float, y3:float) -> str:

    # Check whether its Coincident or not.
    if (x1 == x2 and y1 == y2) or (x1 == x3 and y1 == y3) or (x3 == x2 and y3 == y2):
        return "Coincident"

    # Check if its Collinear
    if (x1 - x2) * (y2 - y3) == (x2 - x3) * (y1 - y2):
        return "Collinear"

    d1_sq = (x2 - x1) ** 2 + (y2 - y1) ** 2
    d2_sq = (x3 - x2) ** 2 + (y3 - y2) ** 2
    d3_sq = (x1 - x3) ** 2 + (y1 - y3) ** 2

    a_sq, b_sq, c_sq = sorted([d1_sq, d2_sq, d3_sq])

    if a_sq + b_sq == c_sq:
        return "Right Angle Triangle"
    elif a_sq + b_sq > c_sq:
        return "Obtuse Angle Triangle"
    else:
        return "Acute Angle Triangle"

print(classify_three_pts(1, 1, 1, 1, 4, 5))   # Coincident
print(classify_three_pts(2, 1, 2, 5, 2, 9))   # Collinear 
print(classify_three_pts(0, 0, 3, 0, 0, 4))   # Right Triangle 
print(classify_three_pts(1, 1, 5, 1, 2, 4))   # Acute Triangle
print(classify_three_pts(0, 0, 4, 0, 5, 1))   # Obtuse Triangle    