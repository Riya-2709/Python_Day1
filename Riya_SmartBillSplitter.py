
# Task 2 - Smart Bill Splitter

print("Smart Bill Splitter")

bill = float(input("Enter total bill amount (₹): "))
people = int(input("Enter number of people: "))
tip_percentage = float(input("Enter tip percentage: "))

# Calculations
tip_amount = (bill * tip_percentage) / 100
total_bill = bill + tip_amount
amount_per_person = total_bill / people

# Output
print("\nBill Summary ")
print(f"Original Bill      : ₹{bill:.2f}")
print(f"Tip Percentage     : {tip_percentage}%")
print(f"Tip Amount         : ₹{round(tip_amount, 2)}")
print(f"Total Bill         : ₹{round(total_bill, 2)}")
print(f"Amount Per Person  : ₹{round(amount_per_person, 2)}")
