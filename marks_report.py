import csv

FILENAME = "marks.csv"

with open(FILENAME, newline="", encoding="utf-8") as file:
    students = list(csv.DictReader(file))

subjects = [key for key in students[0] if key not in ("Student ID", "Name")]

print("Student Marks")
print("-" * 40)
for student in students:
    print(f"{student['Student ID']} | {student['Name']} | " + " | ".join(f"{s}: {student[s]}" for s in subjects))

print("\nAverage marks:")
for subject in subjects:
    average = sum(int(s[subject]) for s in students) / len(students)
    print(f"{subject}: {average:.2f}")

all_marks = [int(student[subject]) for student in students for subject in subjects]
print(f"Overall average: {sum(all_marks) / len(all_marks):.2f}")

print("\nSearch/filter")
choice = input("Enter name or student ID (leave blank to show all): ").strip().lower()
if choice:
    results = [s for s in students if choice in s["Name"].lower() or choice == s["Student ID"]]
else:
    results = students

print("\nFiltered results:")
for student in results:
    print(f"{student['Student ID']} | {student['Name']} | " + " | ".join(f"{s}: {student[s]}" for s in subjects))

if not results:
    print("No matching student found.")
