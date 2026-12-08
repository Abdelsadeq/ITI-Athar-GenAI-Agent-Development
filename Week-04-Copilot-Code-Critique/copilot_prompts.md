# Prompt 1 — Initial Module Generation
Act as a Python developer.

I am working on a small university assignment called "Academic GPA & Credit-Hour Eligibility Calculator".

Read the requirements in `specification.md` and implement them in `gpa_calculator.py`.

Requirements:
- Use Python standard libraries only.
- Create reusable functions for GPA calculation and credit-hour eligibility.
- Validate user inputs and raise clear errors for invalid values.
- Include a simple command-line demonstration using fictional student data.
- Keep the code readable and easy to understand.
- Do not create tests yet. We will test and review the generated code separately.

Explain your implementation briefly after generating the code.


# Prompt 2 — Generate Unit Tests
Review `gpa_calculator.py` and create `test_gpa_calculator.py` using Python's built-in unittest library.

Test the normal cases and edge cases described in `specification.md`, including:
- Correct weighted GPA calculations.
- Failed courses.
- Empty course lists.
- Invalid grades and credit hours.
- CGPA values outside 0.0–4.0.
- Boundary values: 2.0 and 3.5.

Do not modify `gpa_calculator.py`.

Use fictional data only and explain what each test checks.


# Prompt 3 — Fix Floating-Point Overflow 

Review `gpa_calculator.py`.

All 13 existing unit tests passed, but I found an additional bug:

```python
calculate_gpa([("A", 1e308), ("B", 1e308)])
```

Expected result: `3.50`

Actual result: `nan`

This happens because floating-point overflow occurs during the GPA calculation.

Please:

1. Explain the root cause.
2. Fix the issue without changing the existing GPA rules or credit-hour eligibility rules.
3. Add a regression test that reproduces this exact problem.
4. Ensure the original 13 tests still pass.
5. Keep the implementation simple and readable.

Modify only `gpa_calculator.py` and `test_gpa_calculator.py`.