students = [
    {"name": "Ali", "score": 78},
    {"name": "Vali", "score": 91},
    {"name": "Sami", "score": 65},
    {"name": "Aziza", "score": 88},
    {"name": "Jasur", "score": 95}
]

total = 0

for student in students:
    total += student["score"]

average = total / len(students)

print("O'rtacha baho:", average)

for student in students:
    if student["score"] >= average:
        print(student["name"], "yuqori baho olgan")
    else:
        print(student["name"], "pastroq baho olgan")

highest = students[0]

for student in students:
    if student["score"] > highest["score"]:
        highest = student

print("Eng yuqori baho:", highest["name"])
print("Baho:", highest["score"])
