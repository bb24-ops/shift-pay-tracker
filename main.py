from datetime import datetime, timedelta

start = datetime(2026, 12, 10, 16, 0)
end = datetime(2026,12,11,0,0)

start1 = datetime(2026, 12, 13, 16, 0)
end1 = datetime(2026,12,14,0,0)


def calculate_payments(start, end):
    regular_rate = 371
    night_rate = 441

    if end <= start:
        print("Shift end must be after shift start.")
        return

    night_start = start.replace(hour=22, minute=0, second=0, microsecond=0)
    total_hours = (end - start).total_seconds() / 3600

    night_hours = 0
    if end > night_start:
        paid_night_start = max(start, night_start)
        night_hours = (end - paid_night_start).total_seconds() / 3600

    regular_hours = total_hours - night_hours

    regular_pay = regular_hours * regular_rate
    night_pay = night_hours * night_rate

    print(f"Regular hours: {regular_hours:g} h")
    print(f"Night hours: {night_hours:g} h")
    print(f"Total pay: {regular_pay + night_pay:.2f} RSD")




calculate_payments(start1, end1)