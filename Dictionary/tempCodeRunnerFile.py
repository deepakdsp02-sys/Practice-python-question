my_dict = {
    "apple": 50,
    "banana": 20,
    "mango": 40,
    "orange": 10
}

result = dict(sorted(my_dict.items(), key=lambda x: x[1]))

print(result)