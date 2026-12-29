from datetime import date


# Card: how bright is the Moon?
# tonight is a dictionary with tonight's weather: look at the example in data.py
# There was a new Moon (you can't see it at all) on 2000-01-06 and a new one comes every 29.53 days
# date.fromisoformat(tonight["date"]) turns tonight into a date. You can subtract two dates and .days gives you the number
# Then days % 29.53 is the age of the Moon: close to 0 or 29 is a new Moon, close to 15 is a full Moon
# should return a string that says how bright it is, in words
def moon(tonight):
    return ""
