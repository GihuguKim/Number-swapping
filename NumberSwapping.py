# Program to swap three numbers

# Get input from the user
a = int(input("Enter first number (a): "))
b = int(input("Enter second number (b): "))
c = int(input("Enter third number (c): "))

print("\nBefore swapping:")
print(f"a = {a}, b = {b}, c = {c}")

# Swap the numbers
a, b, c = b, c, a

print("\nAfter swapping:")
print(f"a = {a}, b = {b}, c = {c}")
