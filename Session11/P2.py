""" 
1. age <=10 --> Child 
2. age > 10 and age <=18 -->Teenager
3. age > 18 --> Adult 
"""

age=int(input("Enter your age : "))

if age<=10:
    print("Child")
elif age>10 and age <=18:
    print("Teenager")
else:
    print("Adult")