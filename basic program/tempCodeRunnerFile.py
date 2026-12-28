numbers = [1, 2, 4, 6, 7, 9]

missing = []

for i in range(min(numbers), max(numbers) + 1):

    if i not in numbers:
        missing.append(i)

print("Missing numbers:", missing)