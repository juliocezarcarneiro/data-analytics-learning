# Weather vs Latitude

How does the weather change as you move away from the equator?

## What I did

1. **WeatherPy:** generated 614 random cities, pulled their current weather from the OpenWeatherMap API, and plotted temperature, humidity, cloud cover and wind speed against latitude, with a linear regression for each hemisphere.
2. **VacationPy:** filtered the cities down to ideal weather and used the Geoapify API to find a hotel near each one, shown on an interactive map.

## What I found

1. **Temperature:** the strongest pattern. It drops as you move north in the Northern Hemisphere and rises toward the equator in the Southern Hemisphere.
2. **Humidity, cloud cover and wind:** much looser patterns. The points are spread widely, so latitude explains far less here.

## How to run

Copy `api_keys.example.py` to `api_keys.py`, add your own OpenWeatherMap and Geoapify keys, then open the notebooks.

## Sources

GeeksforGeeks tutorials on Python APIs, JSON and Matplotlib scatter plots. ChatGPT was used for coding help.

## Contact

**Julio Carneiro** · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
