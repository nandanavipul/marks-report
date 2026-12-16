import csv

FILENAME = "marks.csv"
OUTPUT = "index.html"

with open(FILENAME, newline="", encoding="utf-8") as file:
    students = list(csv.DictReader(file))

subjects = [key for key in students[0] if key not in ("Student ID", "Name")]


def calculate_averages(selected):
    subject_averages = {
        subject: sum(int(student[subject]) for student in selected) / len(selected)
        for subject in subjects
    }
    overall = sum(subject_averages.values()) / len(subject_averages)
    return subject_averages, overall


print("Student Marks")
print("-" * 40)
for student in students:
    print(f"{student['Student ID']} | {student['Name']} | " + " | ".join(f"{s}: {student[s]}" for s in subjects))

print("\nAverage of all students:")
subject_averages, overall_average = calculate_averages(students)
for subject, average in subject_averages.items():
    print(f"{subject}: {average:.2f}")
print(f"Overall average: {overall_average:.2f}")

print("\nSearch/filter")
choice = input("Enter name or student ID (leave blank to show all): ").strip().lower()
results = students if not choice else [
    student for student in students
    if choice in student["Name"].lower() or choice == student["Student ID"]
]

print("\nFiltered results:")
print(f"Students found: {len(results)}")
for student in results:
    print(f"{student['Student ID']} | {student['Name']} | " + " | ".join(f"{s}: {student[s]}" for s in subjects))

if results:
    subject_averages, overall_average = calculate_averages(results)
    print("\nAverage of selected students:")
    for subject, average in subject_averages.items():
        print(f"{subject}: {average:.2f}")
    print(f"Overall average: {overall_average:.2f}")
else:
    print("No matching student found.")

headers = ''.join(f"<th>{subject}</th>" for subject in subjects)
initial_subject_averages = calculate_averages(students)[0]
initial_overall = calculate_averages(students)[1]
rows = ''.join(
    "<tr data-id='" + student["Student ID"] + "' data-name='" + student["Name"].lower() + "'>"
    "<td>" + student["Student ID"] + "</td><td>" + student["Name"] + "</td>" +
    ''.join(f'<td>{student[subject]}</td>' for subject in subjects) +
    f'<td>{sum(int(student[s]) for s in subjects) / len(subjects):.2f}</td></tr>'
    for student in students
)
initial_average_cells = ''.join(
    f"<td id='average-{i}'>{average:.2f}</td>"
    for i, average in enumerate(initial_subject_averages.values())
)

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
      <thead><tr><th>Student ID</th><th>Name</th>{headers}<th>Student Average</th></tr></thead>
      <tbody id="studentRows">{rows}</tbody>
    </table>
    <table class="averages">
      <thead><tr><th>Overall Average</th>{''.join(f'<th>{subject}</th>' for subject in subjects)}</tr></thead>
      <tbody><tr><td id="overallAverage">{initial_overall:.2f}</td>{initial_average_cells}</tr></tbody>
    </table>
  </div>
  <script>
    const subjects = {subjects!r};

    function filterRows() {{
      const value = document.getElementById('search').value.toLowerCase();
      const visibleRows = [];

      document.querySelectorAll('#studentRows tr').forEach(row => {{
        const matches = row.dataset.name.includes(value) || row.dataset.id.includes(value);
        row.style.display = matches ? '' : 'none';
        if (matches) visibleRows.push(row);
      }});

      if (visibleRows.length === 0) {{
        document.getElementById('overallAverage').textContent = '0.00';
        subjects.forEach((subject, i) => document.getElementById('average-' + i).textContent = '0.00');
        return;
      }}

      let subjectTotals = subjects.map(() => 0);
      let allMarks = 0;

      visibleRows.forEach(row => {{
        const cells = row.querySelectorAll('td');
        subjects.forEach((subject, i) => {{
          const mark = Number(cells[i + 2].textContent);
          subjectTotals[i] += mark;
          allMarks += mark;
        }});
      }});

      const count = visibleRows.length;
      const subjectAverages = subjectTotals.map(total => total / count);
      document.getElementById('overallAverage').textContent = (allMarks / (count * subjects.length)).toFixed(2);
      subjectAverages.forEach((average, i) => {{
        document.getElementById('average-' + i).textContent = average.toFixed(2);
      }});
    }}
  </script>
</body>
</html>
"""

with open(OUTPUT, "w", encoding="utf-8") as file:
    file.write(html)

print(f"\nWeb report created: {OUTPUT}")
