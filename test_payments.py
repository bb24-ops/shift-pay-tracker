import unittest
from datetime import datetime, timedelta
from unittest.mock import patch

from employee import Employee
from excel_import import load_employees, parse_shift
from payments import calculate_employee_pay, monthly_pay, student_rate
from shift import Shift


class SalaryTests(unittest.TestCase):
    def test_boundaries(self):
        for hours, expected in [
            (0, 371), (127.99, 371), (128, 371), (128.01, 398),
            (154.99, 398), (155, 424), (155.01, 424),
            (159.99, 424), (160, 500), (161, 500),
        ]:
            with self.subTest(hours=hours):
                self.assertEqual(student_rate(hours), expected)

    def test_monthly_repricing_after_import(self):
        first = datetime(2026, 12, 1).date()
        rows = [("Ana Test", first + timedelta(days=i), "8-16", True)
                for i in range(20)]
        night = ("Ana Test", first + timedelta(days=20), "22-00", True)
        january = ("Ana Test", first.replace(year=2027, month=1), "16-00", True)
        other = ("Mia Test", first, "8-16", True)
        with patch("excel_import.read_schedule", side_effect=[
            rows[:16], [rows[0], night, january, other]
        ]):
            (ana, mia), notes = load_employees("first.xlsx", "second.xlsx")
        self.assertFalse(notes)
        months = monthly_pay(ana)
        self.assertEqual(months["2026-12"].total(), 128 * 398 + 2 * 467)
        self.assertEqual(months["2027-01"].total(), 6 * 371 + 2 * 467)
        self.assertEqual(calculate_employee_pay(mia), (8, 0, 8 * 371))
        for _, day, code, _ in rows[16:]:
            ana.add_shift(parse_shift(day, code))
        self.assertEqual(monthly_pay(ana)["2026-12"].total(), 160 * 500 + 2 * 467)

    def test_regular_employee_rates(self):
        worker = Employee("A", "B")
        for day in range(1, 22):
            worker.add_shift(parse_shift(datetime(2026, 12, day).date(), "16-00"))
        self.assertEqual(calculate_employee_pay(worker), (126, 42, 126 * 425 + 42 * 525))

    def test_partial_hours(self):
        student = Employee("A", "B", is_student=True)
        student.add_shift(Shift(datetime(2026, 1, 1, 21, 30), datetime(2026, 1, 1, 23)))
        self.assertEqual(calculate_employee_pay(student), (0.5, 1, 652.5))

    def test_invalid_hours(self):
        for code in ("18-02", "7-15", "8-00"):
            with self.assertRaises(ValueError):
                parse_shift(datetime(2026, 1, 1).date(), code)
