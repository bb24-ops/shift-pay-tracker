from datetime import datetime
from payments import calculate_payments
from shift import Shift

def main():
    dateformat = "%Y-%m-%d %H:%M"

    try:
        start = datetime.strptime(input("Start (YYYY-MM-DD HH:MM): "), dateformat)
        end = datetime.strptime(input("End (YYYY-MM-DD HH:MM): "), dateformat)
        shift = Shift(start, end)
    except ValueError:
        print("Please enter a valid date and time in the format YYYY-MM-DD HH:MM")
        return


    calculate_payments(shift)

if __name__ == "__main__":
    main()
