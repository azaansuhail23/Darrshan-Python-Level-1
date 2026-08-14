# Even Number --> positive or negative
# Odd Number --> positive or negative

num=int(input("Enter the number "))

if num%2==0: 
    if num > 0:
        print("Even Positive")
    else:
        print("Even Negative")
else:
    if num > 0:
         print("Odd Positive")
    else:
        print("Odd Negative")