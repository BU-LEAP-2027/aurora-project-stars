from data import get_cities

HOURS = ["17:00", "18:00", "19:00", "20:00", "21:00", "22:00", "23:00",
         "00:00", "01:00", "02:00", "03:00", "04:00", "05:00"]


# Visitors can write anything in the address, so we check it before the page uses it
def read_address(visitor):
    # visitor is a dictionary: ?city=Tokyo&hour=23:00 gives {"city": "Tokyo", "hour": "23:00"}
    city = visitor.get("city")
    if city not in get_cities():
        city = "Boston"

    hour = visitor.get("hour")
    if hour not in HOURS:
        hour = "21:00"

    return {"city": city, "hour": hour}
