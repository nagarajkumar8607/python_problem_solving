# Problem Statement:
#  Given a number from 1 to 7, print the corresponding day of the week (1 for Monday, 2 for Tuesday, …, 7 for Sunday).
# Sample Input:
#  3
# Sample Output:
#  Wednesday
# Ref:
#  Number 3 corresponds to Wednesday in the week (1 → Monday, 2 → Tuesday, …, 7 → Sunday).



n=int(input("Enter a number:"))
if n==1:
    print("Monday")
elif n==2:
    print("Tuesday")   
elif n==3:
    print("Wednesday")
elif n==4:
    print("Thursday")
elif n==5:
    print("Friday")
elif n==6:
    print("Saturday")
elif n==7:
    print("Sunday")
else:
    print("Invaild number")                         
    