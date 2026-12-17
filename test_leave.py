import unittest
from datetime import datetime
from unittest.mock import patch

from openpyxl import Workbook

from excel_import import load_employees
from payments import calculate_employee_pay, paid_leave_days


class LeaveTests(unittest.TestCase):
    def test_schedule_with_both_groups(self):
        book = Workbook()
        sheet = book.active
        sheet.title = "Raspored"
        for day in range(1, 8):
            sheet.cell(2, day + 1, datetime(2026, 12, day))
        for row in (4, 6):
            for col, value in enumerate(
                ["Ana Test", "ALL", "all", "SLAVA", "slava", "OFF", "8-16"], 1
            ):
                sheet.cell(row, col, value)
        sheet["A5"] = "STUDENTI"
        with patch("excel_import.load_workbook", return_value=book):
            (staff, student), notes = load_employees("schedule.xlsx")
        self.assertEqual(notes, [])
        self.assertEqual(paid_leave_days(staff), (2, 1))
        self.assertEqual(calculate_employee_pay(staff), (8, 0, 12304))
        self.assertEqual(paid_leave_days(student), (0, 0))
        self.assertEqual(calculate_employee_pay(student), (8, 0, 2968))
