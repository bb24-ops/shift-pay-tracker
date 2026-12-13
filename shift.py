class Shift:
    def __init__(self, start,end):
        if end <= start:
            raise ValueError("Shift end must be after shift start")
        self.start = start
        self.end = end

    def duration_hours(self):
        return (self.end - self.start).total_seconds() / 3600