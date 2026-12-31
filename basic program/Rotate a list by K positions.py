numbers = [1, 2, 3, 4, 5]

k = 3

k = k % len(numbers)

result = numbers[-k:] + numbers[:-k]

print(result)