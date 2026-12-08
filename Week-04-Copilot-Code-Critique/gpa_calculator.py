"""Calculate semester GPA and credit-hour eligibility."""

from math import isfinite
from numbers import Real
from typing import Iterable, NamedTuple


GRADE_POINTS = {
    "A": 4.0,
    "B": 3.0,
    "C": 2.0,
    "D": 1.0,
    "F": 0.0,
}


class CreditEligibility(NamedTuple):
    """Academic status and maximum credits allowed for the next semester."""

    status: str
    max_credits: int


def calculate_gpa(courses: Iterable[tuple[str, Real]]) -> float:
    """Return the credit-weighted GPA, rounded to two decimal places.

    Each course must be a (letter_grade, credit_hours) pair.
    """
    try:
        course_iterator = iter(courses)
    except TypeError as error:
        message = "courses must be an iterable of (grade, credit_hours) pairs."
        raise TypeError(message) from error

    weighted_points = 0.0
    total_credits = 0.0
    credit_scale = 0.0

    for index, course in enumerate(course_iterator, start=1):
        if not isinstance(course, (tuple, list)) or len(course) != 2:
            raise ValueError(
                f"Course {index} must be a (grade, credit_hours) pair."
            )

        grade, credit_hours = course
        if not isinstance(grade, str):
            raise TypeError(f"Grade for course {index} must be a string.")

        normalized_grade = grade.strip().upper()
        if normalized_grade not in GRADE_POINTS:
            allowed_grades = ", ".join(GRADE_POINTS)
            raise ValueError(
                f"Unsupported grade {grade!r} for course {index}; "
                f"use one of: {allowed_grades}."
            )

        if isinstance(credit_hours, bool) or not isinstance(credit_hours, Real):
            raise TypeError(f"Credit hours for course {index} must be a number.")
        if not isfinite(credit_hours) or credit_hours <= 0:
            raise ValueError(
                f"Credit hours for course {index} must be a finite number greater than zero."
            )

        # Keep accumulated weights scaled to avoid overflowing on large credits.
        if credit_hours > credit_scale:
            rescale = credit_scale / credit_hours
            weighted_points *= rescale
            total_credits *= rescale
            credit_scale = credit_hours

        normalized_credits = credit_hours / credit_scale
        weighted_points += GRADE_POINTS[normalized_grade] * normalized_credits
        total_credits += normalized_credits

    if total_credits == 0:
        raise ValueError("courses must contain at least one course.")

    return round(weighted_points / total_credits, 2)


def determine_credit_eligibility(cgpa: Real) -> CreditEligibility:
    """Return academic status and maximum credits for a cumulative GPA."""
    if isinstance(cgpa, bool) or not isinstance(cgpa, Real):
        raise TypeError("CGPA must be a number between 0.0 and 4.0.")
    if not isfinite(cgpa) or not 0.0 <= cgpa <= 4.0:
        raise ValueError("CGPA must be between 0.0 and 4.0, inclusive.")

    if cgpa < 2.0:
        return CreditEligibility("Academic Warning", 12)
    if cgpa < 3.5:
        return CreditEligibility("Normal", 18)
    return CreditEligibility("Excellent", 21)


def main() -> None:
    """Demonstrate the calculator with fictional student data."""
    fictional_courses = [
        ("A", 3),
        ("B", 4),
        ("A", 3),
        ("C", 2),
    ]
    fictional_cgpa = 3.6

    semester_gpa = calculate_gpa(fictional_courses)
    eligibility = determine_credit_eligibility(fictional_cgpa)

    print("Fictional student results")
    print(f"Semester GPA: {semester_gpa:.2f}")
    print(f"Academic status: {eligibility.status}")
    print(f"Maximum allowed credits next semester: {eligibility.max_credits}")


if __name__ == "__main__":
    main()
