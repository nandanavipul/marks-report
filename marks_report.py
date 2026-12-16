import csv

FILENAME = "marks.csv"
OUTPUT = "index.html"

with open(FILENAME, newline="", encoding="utf-8") as file:
    students = list(csv.DictReader(file))

subjects = [key for key in students[0] if key not in ("Student ID", "Name")]

print("Student Marks")
print("-" * 40)
for student in students:
    print(f"{student['Student ID']} | {student['Name']} | " + " | ".join(f"{s}: {student[s]}" for s in subjects))

print("\nAverage marks:")
subject_averages = {}
for subject in subjects:
    average = sum(int(s[subject]) for s in students) / len(students)
    subject_averages[subject] = average
    print(f"{subject}: {average:.2f}")

all_marks = [int(student[subject]) for student in students for subject in subjects]
overall_average = sum(all_marks) / len(all_marks)
print(f"Overall average: {overall_average:.2f}")

print("\nSearch/filter")
choice = input("Enter name or student ID (leave blank to show all): ").strip().lower()
results = students
if choice:
    results = [s for s in students if choice in s["Name"].lower() or choice == s["Student ID"]]

print("\nFiltered results:")
for student in results:
    print(f"{student['Student ID']} | {student['Name']} | " + " | ".join(f"{s}: {student[s]}" for s in subjects))

if not results:
    print("No matching student found.")

headers = ''.join(f"<th>{subject}</th>" for subject in subjects)
rows = ''.join(
    "<tr><td>" + student["Student ID"] + "</td><td>" + student["Name"] + "</td>" +
    ''.join(f'<td>{student[subject]}</td>' for subject in subjects) + "</tr>"
    for student in students
)
average_cells = ''.join(f"<th>{average:.2f}</th>" for average in subject_averages.values())

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Student Marks Report</title>
  <style>
    body {{font-family: Arial, sans-serif; max-width: 900px; margin: 40px auto; padding: 0 20px; background: #f5f7fa;}}
    h1 {{text-align: center;}} .card {{background: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 8px #ddd;}}
    input {{width: 100%; padding: 10px; margin-bottom: 15px; box-sizing: border-box;}}
    table {{border-collapse: collapse; width: 100%;}} th, td {{border: 1px solid #ddd; padding: 10px; text-align: center;}}
    th {{background: #2563eb; color: white;}} tr:nth-child(even) {{background: #f8fafc;}} .averages {{margin-top: 20px;}}
  </style>
</head>
<body>
  <h1>Student Marks Report</h1>
  <div class="card">
    <input id="search" type="text" placeholder="Search by name or student ID" oninput="filterRows()">
    <table>
      <thead><tr><th>Student ID</th><th>Name</th>{headers}</tr></thead>
      <tbody id="studentRows">{rows}</tbody>
    </table>
    <table class="averages"><thead><tr><th>Overall Average</th>{''.join(f'<th>{subject}</th>' for subject in subjects)}</tr></thead>
      <tbody><tr><th>{overall_average:.2f}</th>{average_cells}</tr></tbody></table>
  </div>
  <script>
    function filterRows() {{
      const value = document.getElementById('search').value.toLowerCase();
      document.querySelectorAll('#studentRows tr').forEach(row => {{
        row.style.display = row.textContent.toLowerCase().includes(value) ? '' : 'none';
      }});
    }}
  </script>
</body>
</html>
"""

with open(OUTPUT, "w", encoding="utf-8") as file:
    file.write(html)

print(f"\nWeb report created: {OUTPUT}")
