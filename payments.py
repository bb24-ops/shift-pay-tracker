from datetime import datetime, timedelta
def calculate_payments(shift):
    start = shift.start
    end = shift.end
    regular_rate = 371
    night_rate = 441


    night_start = start.replace(hour=22, minute=0, second=0, microsecond=0)
    total_hours = shift.duration_hours()

    night_hours = 0
    if end > night_start:
        paid_night_start = max(start, night_start)
        night_hours = (end - paid_night_start).total_seconds() / 3600

    regular_hours = total_hours - night_hours

    regular_pay = regular_hours * regular_rate
    night_pay = night_hours * night_rate

    # print(f"Regular hours per shift: {regular_hours:g} h")
    # print(f"Night hours per shift: {night_hours:g} h")
    # print(f"Total pay per shift: {regular_pay + night_pay:.2f} RSD")

    return regular_hours, night_hours, regular_pay + night_pay