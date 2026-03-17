provinces = [
    {"name": "Alberta", "inital": "AB", "tax": 0.05},
    {"name": "British Columbia", "inital": "BC", "tax": 0.12},
    {"name": "Saskatchewan", "inital": "SK", "tax": 0.11},
    {"name": "Manitoba", "inital": "MB", "tax": 0.12},
    {"name": "Ontario", "inital": "ON", "tax": 0.13},
    {"name": "Quebec", "inital": "QC", "tax": 0.14975},
    {"name": "Newfoundland & Labrador", "inital": "NL", "tax": 0.15},
    {"name": "New Brunswick", "inital": "NB", "tax": 0.15},
    {"name": "Nova Scotia", "inital": "NS", "tax": 0.14},
    {"name": "Prince Edward Island", "PE": 0.15},
    {"name": "Yukon", "inital": "AB", "YT": 0.05},
    {"name": "Northwest Territories", "inital": "NT", "tax": 0.05},
    {"name": "Nunavut", "inital": "NU", "tax": 0.05},
]

def tax_calculator(price, province_name):
    """Calculate the total price including tax for a Canadian province/territory."""
    for p in provinces:
        if str(p["name"]).lower() == province_name.lower() or str(p["inital"]).upper() == province_name.upper():
            tax = price * float(p["tax"])
            total = price + tax
            return total
    raise ValueError(f"Province or territory '{province_name}' not found.") 

x = "-" * 15

print(x + " Tax Calculator for Canada " + x)


print("You can enter the full name of the province or territory or the initals.")

t = True
while t:
    province_input = input("Enter the province or territory: ") 
    cost_input = input("Enter the price of the item: ")

    try:
        cost = float(cost_input)
        total = tax_calculator(cost, province_input)
    except ValueError as e:
        print(f"Error: {e}")
        exit()
    else:
        print(f"The total price is ${total:.2f}")

    finaltax = total - cost
    print(f"The tax is ${finaltax:.2f}")
