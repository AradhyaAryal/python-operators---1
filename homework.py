num = float(input("Enter a number: "))

root = 0
while root * root <= num:
    root += 0.0001   # small step to get close to the root

print("Square root is:", root)
