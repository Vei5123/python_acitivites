w=float(input("enter your weight in kgs"))
h=float(input("enter your height in m"))
BMI=w/h**2
print(round(BMI,2))
if BMI<=18.4:
    print("you are underweight")
elif BMI<24.9:
    print("you are healthy")
elif BMI<=30:
    print("you are overweight")
elif BMI<35:
    print("you are severly overweight")
elif BMI<=40:
    print(" you are obeese")
else:
    print("you are severly overweight")
