from collections import defaultdict
from dataclasses import dataclass
from datetime import timedelta

EMPLOYEE_REGULAR_RATE = 425
EMPLOYEE_NIGHT_RATE = 525
STUDENT_NIGHT_RATE = 467
STUDENT_BASE_RATE = 371
STUDENT_BASE_LIMIT = 128
STUDENT_SECOND_RATE = 398
# Inclusive lower bounds, highest first.
STUDENT_UPPER_TIERS = ((160, 500), (155, 424))
LEAVE_RATE = 371
LEAVE_HOURS_PER_DAY = 8
HOUR = timedelta(hours=1)


def student_rate(hours):
    for minimum, rate in STUDENT_UPPER_TIERS:
        if hours >= minimum:
            return rate
    return STUDENT_SECOND_RATE if hours > STUDENT_BASE_LIMIT else STUDENT_BASE_RATE


@dataclass
class MonthlyPay:
    is_student: bool
    regular: timedelta = timedelta()
    night: timedelta = timedelta()
    annual_days: int = 0
    slava_days: int = 0

    def rates(self):
        if self.is_student:
            return student_rate((self.regular + self.night) / HOUR), STUDENT_NIGHT_RATE
        return EMPLOYEE_REGULAR_RATE, EMPLOYEE_NIGHT_RATE

    def total(self):
        regular_rate, night_rate = self.rates()
        leave_pay = (self.annual_days + self.slava_days) * LEAVE_HOURS_PER_DAY * LEAVE_RATE
        return self.regular / HOUR * regular_rate + self.night / HOUR * night_rate + leave_pay


def paid_dates(employee):
    if employee.is_student:
        return set(), set()
    first_by_year = {}
    for day in sorted(employee.slava_dates):
        first_by_year.setdefault(day.year, day)
    slava = set(first_by_year.values())
    return employee.annual_leave_dates - slava, slava


def paid_leave_days(employee):
    annual, slava = paid_dates(employee)
    return len(annual), len(slava)


def monthly_pay(employee):
    months = defaultdict(lambda: MonthlyPay(employee.is_student))
    for shift in employee.shifts:
        month = months[shift.start.strftime("%Y-%m")]
        regular, night = shift.split_hours()
        month.regular += regular
        month.night += night

    annual, slava = paid_dates(employee)
    for day in employee.annual_leave_dates | employee.slava_dates:
        month = months[day.strftime("%Y-%m")]
        month.annual_days += int(day in annual)
        month.slava_days += int(day in slava)
    return dict(sorted(months.items()))


def calculate_employee_pay(employee):
    months = monthly_pay(employee).values()
    return (
        sum(m.regular / HOUR for m in months),
        sum(m.night / HOUR for m in months),
        sum(m.total() for m in months),
    )


def calculate_payments(shift):
    """Standalone shift for a regular employee."""
    regular, night = shift.split_hours()
    return regular / HOUR, night / HOUR, MonthlyPay(False, regular, night).total()
