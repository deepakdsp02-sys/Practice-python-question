my_dict = {
    "a": 10,
    "b": 20,
    "c": 30
}

result = {value: key for key, value in my_dict.items()}

print(result)