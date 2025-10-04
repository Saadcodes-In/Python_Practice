


students = [
    {"name": "Ali", "score": 85},
    {"name": "Saad", "score": 92},
    {"name": "John", "score": 78},
    {"name": "Sara", "score": 95}
]
sorted_students = sorted(students, key= lambda student : student["score"] , reverse= True)
print(sorted_students)