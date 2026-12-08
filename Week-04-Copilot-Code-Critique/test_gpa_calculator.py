"""Unit tests for GPA calculation and credit-hour eligibility."""

import unittest

from gpa_calculator import calculate_gpa, determine_credit_eligibility


class TestCalculateGpa(unittest.TestCase):
    def test_calculates_credit_weighted_gpa(self) -> None:
        """Checks that grades are weighted by their respective credit hours."""
        courses = [("A", 3), ("B", 2), ("C", 1)]

        self.assertEqual(calculate_gpa(courses), 3.33)

    def test_handles_credit_hours_that_would_overflow(self) -> None:
        """Checks the GPA remains correct when raw weighted totals overflow."""
        courses = [("A", 1e308), ("B", 1e308)]

        self.assertEqual(calculate_gpa(courses), 3.50)

    def test_supports_each_grade_point_value(self) -> None:
        """Checks the specified point values from A through F."""
        courses = [("A", 1), ("B", 1), ("C", 1), ("D", 1), ("F", 1)]

        self.assertEqual(calculate_gpa(courses), 2.0)

    def test_failed_course_contributes_zero_points(self) -> None:
        """Checks that an F adds no points but its credits remain in the average."""
        courses = [("A", 3), ("F", 1)]

        self.assertEqual(calculate_gpa(courses), 3.0)

    def test_rejects_empty_course_list(self) -> None:
        """Checks that GPA cannot be calculated without course credits."""
        with self.assertRaisesRegex(ValueError, "at least one course"):
            calculate_gpa([])

    def test_rejects_zero_or_negative_credit_hours(self) -> None:
        """Checks the required positive-credit validation."""
        for credit_hours in (0, -2):
            with self.subTest(credit_hours=credit_hours):
                with self.assertRaisesRegex(ValueError, "greater than zero"):
                    calculate_gpa([("A", credit_hours)])

    def test_rejects_unsupported_grade(self) -> None:
        """Checks that grades outside A, B, C, D, and F are invalid."""
        with self.assertRaisesRegex(ValueError, "Unsupported grade"):
            calculate_gpa([("E", 3)])

    def test_rejects_non_numeric_credit_hours(self) -> None:
        """Checks that credit hours must be numeric."""
        with self.assertRaisesRegex(TypeError, "must be a number"):
            calculate_gpa([("A", "three")])


class TestCreditHourEligibility(unittest.TestCase):
    def test_cgpa_below_two_gets_academic_warning(self) -> None:
        """Checks the warning status and 12-credit limit below 2.0."""
        self.assertEqual(
            determine_credit_eligibility(1.99),
            ("Academic Warning", 12),
        )

    def test_cgpa_at_two_gets_normal_eligibility(self) -> None:
        """Checks that the 2.0 boundary belongs to the normal tier."""
        self.assertEqual(determine_credit_eligibility(2.0), ("Normal", 18))

    def test_cgpa_between_two_and_three_point_five_is_normal(self) -> None:
        """Checks the normal tier for a CGPA between the stated boundaries."""
        self.assertEqual(determine_credit_eligibility(3.49), ("Normal", 18))

    def test_cgpa_at_three_point_five_gets_excellent_eligibility(self) -> None:
        """Checks that the 3.5 boundary belongs to the excellent tier."""
        self.assertEqual(
            determine_credit_eligibility(3.5),
            ("Excellent", 21),
        )

    def test_cgpa_at_four_is_valid(self) -> None:
        """Checks the inclusive upper bound and its excellent-tier result."""
        self.assertEqual(determine_credit_eligibility(4.0), ("Excellent", 21))

    def test_rejects_cgpa_outside_valid_range(self) -> None:
        """Checks that CGPA values below 0.0 or above 4.0 are rejected."""
        for cgpa in (-0.01, 4.01):
            with self.subTest(cgpa=cgpa):
                with self.assertRaisesRegex(ValueError, "between 0.0 and 4.0"):
                    determine_credit_eligibility(cgpa)


if __name__ == "__main__":
    unittest.main()