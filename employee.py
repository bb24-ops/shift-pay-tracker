class Employee:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.shifts = []

    def add_shift(self, shift):
        self.shifts.append(shift)