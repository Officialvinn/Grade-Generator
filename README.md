# This a project that helps students calcaluate and manage their grades
# Grade Generator & CSV Organizer

## Overview
 This is a two-part project where I built an interactive Python CLI application that enables students to input their grades and calculates their gpa while storing the generatoed cvs files with timestamps
1.#Python Grade Generator**  
   - Enter multiple assignments interactively.
   - Calculates **weighted scores**, **total grades**, **GPA**, and **pass/fail status**.
   - Lists **formative assignments needing resubmission**.
   - Saves data to `grades.csv`.

2. **Bash CSV Organizer**  
   - Archives CSV files into `archive/` with **timestamps**.
   - Logs actions and file contents in `organizer.log`.

---
## Features

- Interactive input with validation (FA/SA, grades 0–100, weights capped at FA=60%, SA=40%).  
- Weighted grade calculations per assignment.  
- GPA calculation on a 5.0 scale.  
- Pass/Fail logic based on category thresholds.  
- Automatic CSV export and archive
