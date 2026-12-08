# GitHub Copilot Code Critique

**Assignment:** Week 04 — Build It with Copilot, Then Critique It

**Module:** Academic GPA & Credit-Hour Eligibility Calculator

## 1. What Copilot Got Right

GitHub Copilot generated a clear and well-organized Python module. It separated GPA calculation from credit-hour eligibility and used simple functions with meaningful names.

The code correctly calculated weighted GPA, handled failed courses, checked invalid inputs, and applied the academic status rules.

Copilot also generated 13 unit tests covering normal cases, invalid inputs, and CGPA boundaries. All 13 tests passed successfully.

## 2. What Copilot Got Wrong

The original code had a floating-point overflow problem.

It checked whether individual credit-hour values were valid but did not handle overflow during calculations.

**Problematic code:**

```python
weighted_points += GRADE_POINTS[normalized_grade] * credit_hours
total_credits += credit_hours
```

**Test input:**

```python
calculate_gpa([("A", 1e308), ("B", 1e308)])
```

**Expected result:** `3.50`

**Actual result:** `nan`

I found this issue by testing the module with extremely large credit-hour values.

The problem occurred because the accumulated values exceeded the floating-point range. Although this input is unrealistic in a university setting, it demonstrates that passing normal tests does not guarantee that generated code handles every edge case.

## 3. What I Had to Change

After identifying the problem, I asked Copilot to fix it without changing the original academic rules.

Copilot introduced a scaling method that normalizes credit-hour values before calculating the weighted GPA.

**Updated code:**

```python
if credit_hours > credit_scale:
    rescale = credit_scale / credit_hours
    weighted_points *= rescale
    total_credits *= rescale
    credit_scale = credit_hours

normalized_credits = credit_hours / credit_scale
weighted_points += GRADE_POINTS[normalized_grade] * normalized_credits
total_credits += normalized_credits
```

I also asked Copilot to add a regression test for the discovered issue.

**Verification results:**

| Test | Before Fix | After Fix |
|---|---|---|
| Original unit tests | 13 passed | 13 passed |
| Overflow test | Returned `nan` | Returned `3.5` |
| Total passing tests | 13 | 14 |

After the changes, all 14 unit tests passed successfully.

## 4. Conclusion

GitHub Copilot helped me build a working Python module quickly and generated useful tests. However, the original code missed an edge case that required additional testing.

This assignment showed me that AI-generated code should not be accepted without review. Copilot is useful for writing and improving code, but developers must still test its behavior, identify problems, and verify any changes.