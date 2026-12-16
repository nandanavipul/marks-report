# Marks Report

A simple Python command-line application that reads student marks from `marks.csv`, prints subject averages and an overall average, and optionally filters the results by student name or ID.

## Requirements

- Python 3

No third-party packages are required.

## CSV format

The `marks.csv` file must use a header row. `Student ID` and `Name` identify each student, and every remaining column is treated as a subject.

```csv
Student ID,Name,Math,Science,English
101,Aarav,78,85,82
102,Meera,92,88,90
```

Subject marks must be integer values.

## Run

From the project directory, run:

```powershell
python marks_report.py
```

The application will display all student marks and averages. It then prompts for a name or student ID:

- Enter text to match a name (for example, `Aarav`) or an exact student ID (for example, `101`).
- Leave the prompt blank to show all students again.
- If no student matches, the application displays `No matching student found.`

## Files

- `marks_report.py` - reads and processes `marks.csv`.
- `marks.csv` - student names, IDs, and subject marks.
- `.gitignore` - excludes local Python and editor-generated files from Git.