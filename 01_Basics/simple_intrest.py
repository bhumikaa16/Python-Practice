# Program:Simple Interest
# Author: Bhumi
# Date: 20-07-2026

principal = float(input("Enter Principal: "))
rate = float(input("Enter Rate: "))
time = float(input("Enter Time: "))

si = (principal * rate * time) / 100

print("Simple Interest =", si)