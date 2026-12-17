from payments import HOUR, monthly_pay


def print_summary(employee):
    worker_type = "Student" if employee.is_student else "Employee"
    print(f"\n{employee.first_name} {employee.last_name} ({worker_type}) | {len(employee.shifts)} shifts")
    for period, month in monthly_pay(employee).items():
        regular_rate, night_rate = month.rates()
        print(
            f"{period} | Regular: {month.regular / HOUR:g} h x {regular_rate} RSD | "
            f"Night: {month.night / HOUR:g} h x {night_rate} RSD | "
            f"Paid days (ALL: {month.annual_days}, SLAVA: {month.slava_days}) | "
            f"Estimated total: {month.total():.2f} RSD"
        )
