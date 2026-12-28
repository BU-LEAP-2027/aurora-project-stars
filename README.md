# Can I see the stars in Boston tonight?

You want to go outside and look at the stars, but clouds, a bright Moon or a late sunset can ruin it. Your page already knows how cloudy it will be at 9 pm. Can you make it give one clear answer: yes or no?

**Run it:** right-click `make_page.py`, choose **Run**, then open `page.html` in your browser. How cloudy will it be tonight?

**Start with [GUIDE.md](GUIDE.md):** it shows you how to set up your team, and how to finish a card.

## Must-do cards

Start with these! Each card is a task for your Kanban board: one person, one file. The files in `parts/` are already connected to the page, so as soon as your function returns some text, you will see it.

| Card | File | Done when |
|---|---|---|
| **Level 1.** Yes or no? | `parts/verdict.py` | The page gives one clear answer, in big letters |
| **Level 1.** When does it get dark? | `parts/sunset.py` | It shows the sunset, and when it's really dark |
| **Level 2.** Make it look good | `style.css` | Nobody would guess that it started black and white, and it's easy to read on a phone |
| **Level 2.** What should I wear? | `parts/cold.py` | The advice changes with the temperature |
| **Level 3.** How bright is the Moon? | `parts/moon.py` | It says so in words, and a test checks one date you looked up |
| **Level 3.** The whole night | `parts/whole_night.py` | A table shows every hour, and the best hour stands out |
| **Level 3.** Test a teammate's part | `test_parts.py` | Every finished part has a test, and all of them pass |

## Wow cards

Done with the must-do cards? Pick any of these, in any order! For a new part, make a new file in `parts/`. Don't forget to import it and add it in `page.py`, or it won't show up.

| Card | How to start | Done when |
|---|---|---|
| The sky above you | Put this in an `<iframe>`: `https://virtualsky.lco.global/embed/index.html?longitude=-71.11&latitude=42.35&projection=stereo` | The page shows tonight's stars with their names |
| Draw your own star map | After the first sky card: ask AI how to turn a star's position into a place on the screen | The brightest 20 stars are in the right place |
| The best hour | Find the hour with the fewest clouds | The page says: go outside at 23:00 |
| Other cities | Read `visitor.get("city")`. `data.py` needs the city's latitude and longitude | Adding `?city=Tokyo` to the address changes the answer |
| Draw the Moon | Ask AI for an SVG picture of a Moon | The shape matches tonight's Moon |
| The next 7 nights | Change `forecast_days` in `data.py` | It names the best night of the week |
| Shooting stars | Look up this year's meteor showers and write a `meteors.csv` | It counts the days until the next one |

**Where the weather comes from:** [Open-Meteo](https://open-meteo.com), free and without a key.
