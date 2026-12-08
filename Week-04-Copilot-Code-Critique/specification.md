# Module Specification

**Module Name:** Academic GPA & Credit-Hour Eligibility Calculator

**Purpose:** Calculate a student's semester GPA and determine their maximum allowed credit hours based on their cumulative GPA.

### Inputs

- List of courses, each containing a letter grade and credit hours.
- Current cumulative GPA (CGPA), between 0.0 and 4.0.

### Outputs

- Semester GPA, rounded to two decimal places.
- Maximum allowed credit hours for the next semester.
- Academic status (Academic Warning, Normal, or Excellent).

### Rules

**GPA Calculation:**

Semester GPA = Sum of (Grade Points × Credit Hours) / Total Credit Hours.

Grade points:

| Grade | Points |
|---|---:|
| A | 4.0 |
| B | 3.0 |
| C | 2.0 |
| D | 1.0 |
| F | 0.0 |

**Credit-Hour Eligibility:**

| CGPA | Academic Status | Maximum Credits |
|---|---|---:|
| Below 2.0 | Academic Warning | 12 |
| 2.0 to below 3.5 | Normal | 18 |
| 3.5 to 4.0 | Excellent | 21 |

These are simplified example rules for this assignment, not official university regulations.

### Edge Cases

- Empty course list.
- Zero or negative credit hours.
- Unsupported letter grades.
- CGPA outside the 0.0–4.0 range.
- Boundary values such as CGPA = 2.0 and CGPA = 3.5.

### Expected Behavior

The module should validate inputs, calculate the correct GPA, determine academic status and credit-hour eligibility, and provide clear error messages for invalid data.