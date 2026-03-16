# Program to convert temperature

temp = float(input("Enter temperature: "))
unit = input("Enter unit (C/F): ")

if unit == "C" or unit == "c":
    f = (temp * 9/5) + 32
    print("Temperature in Fahrenheit:", f)

elif unit == "F" or unit == "f":
    c = (temp - 32) * 5/9
    print("Temperature in Celsius:", c)

else:
    print("Wrong unit entered")