height=float(input("Enter the height (m) " ))
weight=float(input("Enter the weight (kg) "))


BMI=round(weight/(height**2),2)
print(BMI)


if BMI<18.5:
    print("Underweight")
elif BMI>18.5 and BMI<24.9:
    print("Normal Weight")
elif BMI>25.0 and BMI<29.9:
    print("Overweight")
elif BMI>30.0 and BMI<34.9:
    print("Obesity Class 1")
elif BMI>35.0 and BMI<39.9:
    print("Obesity Class 2")
else:
    print("Obesity Class 3")