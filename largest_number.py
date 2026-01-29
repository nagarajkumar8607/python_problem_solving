# Problem Statement:
#  Take input for 3 numbers from the user, find the largest among them.
# Sample Input:
#  5
#  12
#  9
# Sample Output:
#  12
# Ref:
#  Among 5, 12, and 9 → the largest number is 12.


# m = int(input("Enter first number: "))
# n = int(input("Enter second number: "))
# o = int(input("Enter third number: "))

# if m >= n and m >= o:
#     print(m)
# elif n >= m and n >= o:
#     print(n)
# else:
#     print(o)
         
         
         
         
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
if a>b and a>c:
    print("A is a greater")
elif b>c and b>a:
    print("B is a grater")    
elif b<c and c>a:
    print("C is a grater")
else:
    print("same")    
