words = ["apple", "ant", "banana", "ball", "cat", "car"]

result = {}

for word in words:
    first_char = word[0]

    if first_char not in result:
        result[first_char] = []

    result[first_char].append(word)

print(result)