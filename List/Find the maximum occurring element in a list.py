numbers = [1, 2, 3, 2, 4, 2, 5, 3, 3, 3]

count = {}

for i in numbers:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1

max_element = max(count, key=count.get)

print("Maximum occurring element:", max_element)
print("Frequency:", count[max_element])