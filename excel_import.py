from pathlib import Path
from openpyxl import load_workbook
from datetime import datetime, time, timedelta
from shift import Shift
from employee import Employee
from report import print_summary

def read_schedule(path):
    workbook = load_workbook(path, read_only=True, data_only=True)

    try:
        sheet = workbook["Raspored"]
        dates = next(sheet.iter_rows(min_row=2, max_row=2, min_col=2, max_col=8, values_only=True))

        entries = []
        is_student = False

        for name, *cells in sheet.iter_rows(min_row=4, max_col=8, values_only=True):
            if not name:
                continue
            if name.strip().upper() == "STUDENTI":
                is_student = True
                continue

            for date,value in zip(dates, cells):
                if value is None:
                    continue

                shift_code = str(value).strip()
                if not shift_code or shift_code.lower() == "off":
                    continue

                entries.append((name.strip(), date.date(), shift_code, is_student))

        return entries
    finally:
        workbook.close()

def parse_shift(date, shift_code):
    start_hour, end_hour = map(int, shift_code.split("-"))

    start = datetime.combine(date, time(start_hour))
    end = datetime.combine(date, time(end_hour))

    if end < start:
        end += timedelta(days=1)

    return Shift(start, end)

def load_employees(path, *other_paths):
    employees = {}
    notes = []

    entries = (entry for file in (path, *other_paths) for entry in read_schedule(file))
    for name, date, shift_code, is_student in dict.fromkeys(entries):
        key = (name, is_student)
        if key not in employees:
            first_name, last_name = name.rsplit(maxsplit=1)
            employees[key] = Employee(first_name, last_name, is_student=is_student)
        employee = employees[key]

        code = shift_code.lower()
        if code == "all":
            employee.annual_leave_dates.add(date)
            continue
        if code == "slava":
            employee.slava_dates.add(date)
            continue

        try:
            shift = parse_shift(date, shift_code)
        except ValueError as error:
            notes.append(f"{name} | {date:%d.%m.%Y} | {shift_code}: {error}")
            continue

        employee.add_shift(shift)

    return list(employees.values()), notes

if __name__ == "__main__":
    import sys

    default_path = Path(__file__).with_name("shift-schedule-14-20-decembar-2026.xlsx")
    employees, notes = load_employees(*(sys.argv[1:] or [default_path]))
    for employee in employees:
        print_summary(employee)
    for note in notes:
        print(note)
