Reset = '\033[0m'
Green = '\033[32m'

year = int(input("which year would you like to verify as a leap year: "))

if year % 4 == 0:
    if year % 100 != 0:
        print(f"{Green}{year}{Reset} is a leap year")
    elif year % 100 == 0 and year % 400 == 0:
        print(f"{Green}{year}{Reset} is a leap year")
    else:
        print(f"{Green}{year}{Reset} is not a leap year")
else:
    print(f"{Green}{year}{Reset} is not a leap year")
