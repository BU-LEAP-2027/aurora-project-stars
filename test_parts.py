from address import read_address
from parts.clouds import clouds

# A made-up night, so the tests don't need the internet
TONIGHT = {
    "date": "2027-01-06",
    "sunset": "16:27",
    "sunrise": "07:13",
    "hours": [
        {"time": "20:00", "clouds": 90, "temperature": 33.0},
        {"time": "21:00", "clouds": 10, "temperature": 30.5},
        {"time": "22:00", "clouds": 5, "temperature": 28.0},
    ],
}


def test_clouds_at_9_pm():
    assert "10%" in clouds(TONIGHT, "21:00")


def test_address_with_city_and_hour():
    assert read_address({"city": "Tokyo", "hour": "23:00"}) == {"city": "Tokyo", "hour": "23:00"}


def test_strange_address_gives_boston_at_9_pm():
    assert read_address({"city": "<b>Hogwarts</b>", "hour": "99"}) == {"city": "Boston", "hour": "21:00"}
