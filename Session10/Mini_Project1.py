name=input("Enter your name ")

sub1=int(input("Enter the subject 1 marks "))
sub2=int(input("Enter the subject 2 marks "))
sub3=int(input("Enter the subject 3 marks "))


total_marks=sub1+sub2+sub3
average_marks=total_marks//3

print("Total Marks =" , total_marks)
print("Average Marks =" ,average_marks)

""" 
print(total_marks)
print(average_marks) 
"""

#* 50%>= --> Passed

if total_marks >=150:
    print(f"{name} is Passed")
else:
    print(f"{name} is Failed")