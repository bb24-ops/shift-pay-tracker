from pathlib import Path
from openpyxl import load_workbook
from datetime import datetime, time, timedelta
from shift import Shift
from employee import Employee

def read_schedule(path):
    workbook = load_workbook(path, read_only=True, data_only=True)

    try:
        sheet = workbook["Raspored"]
        dates = next(sheet.iter_rows(min_row=2, max_row=2, min_col=2, max_col=8, values_only=True))

        entries = []

        for name, *cells in sheet.iter_rows(min_row=4, max_col=8, values_only=True):
            if not name or name.strip().upper() == "STUDENTI":
                continue

            for date,value in zip(dates, cells):
                if value is None:
                    continue

                shift_code = str(value).strip()
                if not shift_code or shift_code.lower() == "off":
                    continue

                entries.append((name.strip(), date.date(), shift_code))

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

def load_employees(path):
    employees = {}
    notes = []

    for name, date, shift_code in read_schedule(path):
        if name not in employees:
            first_name, last_name = name.rsplit(maxsplit=1)
            employees[name] = Employee(first_name, last_name)

        code = shift_code.lower()
        if code == "all":
            notes.append(f"{name} | {date:%d.%m.%Y} | Annual leave")
            continue
        if code == "slava":
            notes.append(f"{name} | {date:%d.%m.%Y} | Slava: check pay")
            continue

        try:
            shift = parse_shift(date, shift_code)
        except ValueError as error:
            notes.append(f"{name} | {date:%d.%m.%Y} | {shift_code}: {error}")
            continue

        employees[name].add_shift(shift)

    return list(employees.values()), notes

if __name__ == "__main__":
    path = Path(__file__).with_name("shift-schedule-14-20-decembar-2026.xlsx")

    employees, notes = load_employees(path)
    for employee in employees:
        print(
            f"{employee.first_name} {employee.last_name}: {len(employee.shifts)} shifts"
        )
    for note in notes:
        print(note)


