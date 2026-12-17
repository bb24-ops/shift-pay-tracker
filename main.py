from datetime import datetime

from employee import Employee
from report import print_summary
from shift import Shift

def read_datetime(date):
    while True:
        try:
            return datetime.strptime(input(date), "%Y-%m-%d %H:%M")
        except ValueError:
            print("Enter valid date and time in the format YYYY-MM-DD HH:MM")

def read_name(text):
    while True:
        name = input(text).strip()
        if len(name) >= 2 and name.isalpha():
            return name
        print("Enter at least two letters.")

def read_employee():
    employee_name = read_name("Enter employee name: ")
    employee_surname = read_name("Enter employee surname: ")
    category = input("Student? (y/n, default n) ").strip().lower()
    while category not in ("", "y", "n"):
        category = input("Please enter y or n: ").strip().lower()
    employee = Employee(employee_name, employee_surname, is_student=category == "y")
    while True:
        try:
            number_of_days = int(input("How many shifts would you like to enter? "))
        except ValueError:
            print("Please enter a whole number")
            continue
        if number_of_days > 0:
            break
        print("Please enter at least one shift")
    for day in range(1, number_of_days + 1):
        while True:
            start = read_datetime(f"Shift {day} start (YYYY-MM-DD HH:MM): ")
            end = read_datetime(f"Shift {day} end (YYYY-MM-DD HH:MM): ")
            try:
                shift = Shift(start, end)
            except ValueError as error:
                print(error)
                continue
            employee.add_shift(shift)
            break
    return employee

def main():
    employees = []
    while True:
        employee = read_employee()
        employees.append(employee)
        answer = input("Would you like to add another employee? (y/n) ").strip().lower()
        while answer not in ("y", "n"):
            answer = input("Please enter y or n").strip().lower()
        if answer == "n":
            break
    for employee in employees:
        print_summary(employee)

if __name__ == "__main__":
    main()
