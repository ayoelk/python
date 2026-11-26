

def ft_water_reminder():
    daysince = input("Days since last watering: ")
    if int(daysince) < 3:
        print("Plants are fine")
    else:
        print("Water the plants!")
        