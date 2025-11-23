weight=float(input("Enter your weight in kg:"))
height=float(input("Enter your height in m:"))

BMI=weight/(height**2)
print(f"Your BMI is:{BMI:.2f}")

if BMI<18.5:
    print("Underweight")
elif 18.5<BMI<24.9:
 print("Healthy")
