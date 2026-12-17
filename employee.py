class Employee:
    def __init__(self, first_name, last_name, *, is_student=False):
        self.first_name = first_name
        self.last_name = last_name
        self.shifts = []
        self.is_student = is_student
        self.annual_leave_dates = set()
        self.slava_dates = set()

    def add_shift(self, shift):
        self.shifts.append(shift)
