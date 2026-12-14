from datetime import timedelta


class Shift:
    def __init__(self, start,end):
        if end <= start:
            raise ValueError("Shift end must be after shift start")

        if end - start > timedelta(hours=12):
            raise ValueError("A shift cannot be longer than 12 hours.")

        self.start = start
        self.end = end



    def duration_hours(self):
        return (self.end - self.start).total_seconds() / 3600