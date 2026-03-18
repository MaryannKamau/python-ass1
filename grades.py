student_grademanager={
    "Owen Silver": 90,
    "Emily Davis": 85,
    "Michael Brown": 92,
    "Sophia Wilson": 88,
    "James Taylor": 95
}

average_score = sum(student_grademanager.values()) / len(student_grademanager)

highest_student = max(student_grademanager, key=student_grademanager.get)
highest_score = student_grademanager[highest_student]

student_names = [name.upper() for name in student_grademanager.keys()]
print("Average Score:", average_score)
print("Highest Score:", highest_student,highest_score) 
print("Student:", student_names)

