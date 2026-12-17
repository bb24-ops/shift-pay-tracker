from datetime import time, timedelta


class Shift:
    def __init__(self, start, end):
        if end <= start:
            raise ValueError("Shift end must be after shift start")
        if end - start > timedelta(hours=12):
            raise ValueError("A shift cannot be longer than 12 hours.")
        if start.time() < time(8) or (end.date() != start.date() and end.time() != time.min):
            raise ValueError("Shifts must be within 08:00-00:00.")

        self.start = start
        self.end = end

    def duration_hours(self):
        return (self.end - self.start).total_seconds() / 3600

    def split_hours(self):
        night_start = self.start.replace(hour=22, minute=0, second=0, microsecond=0)
        night = max(timedelta(), self.end - max(self.start, night_start))
        return self.end - self.start - night, night
