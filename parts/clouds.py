def clouds(tonight):
    for hour in tonight["hours"]:
        if hour["time"] == "21:00":
            return f"<p>Clouds at 9 pm: {hour['clouds']}%</p>"
