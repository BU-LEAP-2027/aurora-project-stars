import csv
import json
import urllib.request

URL = (
    "https://api.open-meteo.com/v1/forecast?hourly=cloud_cover,temperature_2m&daily=sunset,sunrise"
    "&temperature_unit=fahrenheit&timezone=auto&forecast_days=2"
)


# Reads cities.csv. It gives back a dictionary, where the key is the name of the city:
# {
#     "Boston": {"city": "Boston", "country": "US", "latitude": "42.36", "longitude": "-71.06"},
#     ...one line for every city
# }
def get_cities():
    cities = {}
    with open("cities.csv", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            cities[row["city"]] = row
    return cities


# Downloads tonight's weather in a city, for example "Boston". It gives back something like this:
# {
#     "date": "2027-01-06",
#     "sunset": "16:27",
#     "sunrise": "07:13",
#     "hours": [
#         {"time": "17:00", "clouds": 40, "temperature": 31.5},
#         ...until 05:00
#     ]
# }
# clouds: 0 is a clear sky, 100 is all clouds.
def get_tonight(city):
    place = get_cities()[city]
    url = f"{URL}&latitude={place['latitude']}&longitude={place['longitude']}"
    with urllib.request.urlopen(url) as response:
        weather = json.load(response)

    hours = []
    for i in range(17, 30):    # 17 is 5 pm today, 29 is 5 am tomorrow
        hours.append({
            "time": weather["hourly"]["time"][i][-5:],
            "clouds": weather["hourly"]["cloud_cover"][i],
            "temperature": weather["hourly"]["temperature_2m"][i],
        })
    return {
        "date": weather["daily"]["time"][0],
        "sunset": weather["daily"]["sunset"][0][-5:],
        "sunrise": weather["daily"]["sunrise"][1][-5:],
        "hours": hours,
    }
