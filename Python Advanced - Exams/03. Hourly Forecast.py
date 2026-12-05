ORDER = {"Rainy": 2, "Cloudy": 1, "Sunny": 0}


def forecast(*args):
    by_weather =  sorted(args, key=lambda x: (ORDER[x[1]], x[0]))
    return "\n".join(f"{city} - {weather}" for city, weather in by_weather)


print(forecast(
    ("Sofia", "Sunny"),
    ("London", "Cloudy"),
    ("New York", "Sunny")))

print(forecast(
    ("Beijing", "Sunny"),
    ("Hong Kong", "Rainy"),
    ("Tokyo", "Sunny"),
    ("Sofia", "Cloudy"),
    ("Peru", "Sunny"),
    ("Florence", "Cloudy"),
    ("Bourgas", "Sunny")))

print(forecast(
    ("Tokyo", "Rainy"),
    ("Sofia", "Rainy")))