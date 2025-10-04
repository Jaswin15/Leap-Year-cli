def is__leap_year(year):
    """ Return true if year is a leapyear else returns False """
    if year % 4 == 0:
        if year % 100 != 0 or year % 400 == 0:
            return True
        return False
# infinite loop to ask for input
while True:
    try:
        year = int(input("Enter year: "))
        if year == 0:
            print("Good bye!")
            break
# check if is leap year or not
        if is__leap_year(year):
            print(f"{year} is a leap year.")
        else:
            print(f"{year} is not a leap year.")
    except ValueError:
        print("Invalid input. please enter a valid number.")
