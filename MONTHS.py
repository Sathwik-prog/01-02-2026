from datetime import date, datetime
import calendar

# calling the today
# function of date class
today = date.today()
now = datetime.now()

print("Today's date is", today)
print("\nCurrent Date and time is", now)

# Printing date's components
print("\nDate components:", today.year, today.month, today.day)

# Printing all months names
print("\nMonths Names:")

for month in range(1, 13):
    print(calendar.month_name[month])
