## BMI AND HEALTH RISK CALCULATOR

input("Welcome to the BMI and Health Risk Calculator!! Press Enter to continue.")
height = float(input("Please enter the height in meters (not centimeters): "))
weight = float(input("Please enter the weight in kilograms: "))
bmi = weight / (height ** 2)
print(f"Your BMI is: {bmi:.2f}")

## WORLD HEALTH ORGANIZATION ADULT BMI CLASSIFICATION
if bmi < 16.0:
    print("Critically underweight. May be at risk of severe nutritional deficiency and osteoporosis.")
elif 16.0 <= bmi < 16.9:
    print("Moderately underweight. May be at risk of nutritional deficiency and osteoporosis.")
elif 17.0 <= bmi < 18.4:
    print("Mildly underweight. May be at risk of nutritional deficiency and osteoporosis.")
elif 18.5 <= bmi < 24.9:
    print("Normal weight range.")
elif 25 <= bmi < 29.9:
    print("Overweight (Pre-obese). May be at risk of cardiovascular disease and type 2 diabetes.")
elif 30 <= bmi < 34.9:
    print("Overweight (Obesity Class I). May be at risk of cardiovascular disease and type 2 diabetes.")
elif 35 <= bmi < 39.9:
    print("Overweight (Obesity Class II). May be at high risk of cardiovascular disease and type 2 diabetes.")

else:
    print("Overweight (Morbidly Obese, Obesity Class III). May be at high risk of cardiovascular disease and type 2 diabetes and various health complications.")