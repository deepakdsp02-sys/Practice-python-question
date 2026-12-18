# Sample list of numbers
numbers = [30, 10, -45, 5, 20]

minimum = numbers[0]

for i in numbers:
    if i < minimum:
        minimum = i

# Print the minimum value
print("The smallest number in the list is:", minimum)