# Card: choose the hour
# tonight is a dictionary with tonight's weather: look at the example in data.py
# hour is a string like "23:00". Right now this function ignores it: it always shows 21:00
# should return a string with the clouds at the hour that the visitor chose
def clouds(tonight, hour):
    for weather_at_hour in tonight["hours"]:
        if weather_at_hour["time"] == "21:00":
            return f"<p>Clouds at 21:00: {weather_at_hour['clouds']}%</p>"
