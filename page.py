from data import get_tonight
from parts.choose_city import choose_city
from parts.clouds import clouds
from parts.cold import cold
from parts.moon import moon
from parts.sunset import sunset
from parts.verdict import verdict
from parts.whole_night import whole_night


# args is a dictionary with what the visitor chose: {"city": "Boston", "hour": "21:00"}
def build_page(args):
    city = args["city"]
    tonight = get_tonight(city)
    with open("style.css", encoding="utf-8") as file:
        style = file.read()

    return f"""<!DOCTYPE html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<style>{style}</style>
<h1>Can I see the stars in {city} tonight?</h1>
{verdict(tonight)}
{clouds(tonight, args["hour"])}
{sunset(tonight)}
{moon(tonight)}
{cold(tonight)}
{whole_night(tonight)}
{choose_city(city)}
"""
