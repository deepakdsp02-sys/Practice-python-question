# Input two variables
a = input("Enter the value of the first variable (a): ")
b = input("Enter the value of the second variable (b): ")

# Display the original values
print(f"Original values: a = {a}, b = {b}")

# Swap the values using a temporary variable
temp = a
a = b
b = temp
# Display the swapped values
print(f"Swapped values: a = {a}, b = {b}")

# Enter the value of the first variable (a): 5
# Enter the value of the second variable (b): 6
# Original values: a = 5, b = 6
# Swapped values: a = 6, b = 5