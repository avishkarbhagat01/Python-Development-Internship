import csv
input_file = "student_marks.csv"
output_file = "updated_student_marks.csv"

with open(input_file, mode="r", newline="") as file:
    reader = csv.DictReader(file)
    students = list(reader)

for student in students:
    subjects = ["Maths","Physics","Chemistry","English","Biology","Economics","History","Civics"]
    total = 0

    for subject in subjects:
        mark = student[subject]
        if mark == "":
            mark = 0
        else:
            mark = float(mark)

        total += mark

    average = total / len(subjects)
    student["Total_Marks"] = total
    student["Average"] = round(average, 2)
fieldnames = students[0].keys()

with open(output_file, mode="w", newline="") as file:

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(students)

print("New CSV file created successfully!")
print("File Name:", output_file)