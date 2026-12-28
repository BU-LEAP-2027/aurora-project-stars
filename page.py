from data import get_tonight
from parts.clouds import clouds
from parts.cold import cold
from parts.moon import moon
from parts.sunset import sunset
from parts.verdict import verdict
from parts.whole_night import whole_night


def build_page(visitor):
    tonight = get_tonight()
    with open("style.css", encoding="utf-8") as file:
        style = file.read()

    return f"""<!DOCTYPE html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<style>{style}</style>
<h1>Can I see the stars in Boston tonight?</h1>
{verdict(tonight)}
{clouds(tonight)}
{sunset(tonight)}
{moon(tonight)}
{cold(tonight)}
{whole_night(tonight)}
"""
