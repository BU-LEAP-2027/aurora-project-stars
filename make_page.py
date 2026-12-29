from page import build_page

# Try other values here. Online, they come from the address: ?city=Tokyo&hour=23:00
ARGS = {"city": "Boston", "hour": "21:00"}

with open("page.html", "w", encoding="utf-8") as file:
    file.write(build_page(ARGS))

print("Now open page.html in your browser")
