# Problem Statement:
#  Given the cost price and selling price of an item, check whether it results in a profit, a loss, or no profit/loss.
# Sample Input:
#  Cost Price: 500
#  Selling Price: 650
# Sample Output:
#  PROFIT
# Ref:
#  Since Selling Price (650) > Cost Price (500), it results in a PROFIT of 150.


cp = int(input("Enter Cost Price: "))
sp = int(input("Enter Selling Price: "))

if sp > cp:
    print("PROFIT")
elif sp < cp:
    print("LOSS")
else:
    print("NO PROFIT / NO LOSS")
