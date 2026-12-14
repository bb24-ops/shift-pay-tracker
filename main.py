from datetime import datetime

from employee import Employee
from payments import calculate_payments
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

def main():
    employee_name = read_name("Enter employee name: ")
    employee_surname = read_name("Enter employee surname: ")
    employee = Employee(employee_name, employee_surname)
    while True:
        try:
            number_of_days = int(input("How many shifts would you like to enter? "))
        except ValueError:
            print("Please enter a whole number")
            continue
        if number_of_days > 0:
            break
        print("Please enter at least one shift")

    total_pay = 0
    for day in range(1, number_of_days + 1):
        while True:
            start = read_datetime(f"Shift {day} start (YYYY-MM-DD HH:MM): ")
            end = read_datetime(f"Shift {day} end (YYYY-MM-DD HH:MM): ")
            try:
                shift = Shift(start, end)
                employee.add_shift(shift)
            except ValueError as error:
                print(error)
                continue
            break

    total_pay = 0
    for shift in employee.shifts:
        total_pay += calculate_payments(shift)

    print(
        f"Total payment for {employee.first_name} {employee.last_name}: "
        f"{total_pay:.2f} RSD"
    )
if __name__ == "__main__":
    main()
