marks = {
    "Deepak": 85,
    "Rahul": 92,
    "Amit": 78,
    "Sanjay": 95
}

result = max(marks, key=marks.get)

print(result)