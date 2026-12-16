# Marks Report

A Python marks report that reads `marks.csv`, calculates subject and overall averages, filters students, and generates `index.html` for GitHub Pages.

## Run locally

```powershell
python marks_report.py
```

Press Enter at the search prompt to generate the complete report. Open `index.html` in a browser.

## GitHub Pages

1. Push all files to GitHub.
2. Open **Settings → Pages**.
3. Under **Build and deployment**, select **Deploy from a branch**.
4. Choose `main` and `/ (root)`.
5. Save and open the Pages URL.

The HTML page includes a live name or student ID search.

## CSV format

```csv
Student ID,Name,Math,Science,English
101,Aarav,78,85,82
```

Every column after `Name` is treated as a subject. Marks must be integers.

## Files

- `marks_report.py` — generates the report and `index.html`.
- `marks.csv` — student details and marks.
- `index.html` — GitHub Pages report.