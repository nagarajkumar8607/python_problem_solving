# Discount Calculation:
# Problem Statement:
#  Given the purchase amount, calculate the discount and final price based on the rules:
# If amount ≥ 1000 → 10% discount


# If 500 ≤ amount < 1000 → 5% discount


# If amount < 500 → No discount


# Sample Input:
#  1200
# Sample Output:
#  Discount: 120
#  Final Price: 1080
# Ref:
#  Since the amount is 1200 (≥ 1000), discount = 10% of 1200 = 120.
#  Final price = 1200 


amount = int(input("Enter purchase amount: "))

if amount >= 1000:
    discount = amount * 10 / 100
elif amount >= 500:
    discount = amount * 5 / 100
else:
    discount = 0

final_price = amount - discount

print("Discount:", int(discount))
print("Final Price:", int(final_price))
