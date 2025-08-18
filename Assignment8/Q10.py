def is_leap_year(year):
    if (year % 400 == 0) or (year % 100 != 0 and year % 4 == 0):
        return True
    else:
        return False

y = int(input("Enter a year: "))
if is_leap_year(y):
    print(y, "is a Leap Year")
else:
    print(y, "is NOT a Leap Year")
