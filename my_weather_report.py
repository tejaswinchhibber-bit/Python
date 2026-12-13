import datetime
import calendar

city = input("enter your city name:")
temp = float(input("enter today's temperature in C:"))
print("The Name Of The City Is:", city)
print("The Temperature Today Is:",temp)

if temp > 35:
    print("Warning:It is Very Hot Today")
    
if temp > 25:
    print("Great Day To Go Outside!")
else:
    print("Grab A Jacket Before You Go Out")
    
    
if temp > 35:
    print("Weather: Scorching Hot")
elif temp > 25:
    print("Weather: warm and sunny")
elif temp > 15:
    print("Weather: Cool And Breezy")
else:
    print("Weather: Cold - Stay Warm!")
    
now = datetime.datetime.now()
print("Today's Date Is:",now)

print("city:",city)
print("time now👀",now)

print(calendar.calendar(now.year))