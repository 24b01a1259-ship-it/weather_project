from django.shortcuts import render
import requests

def weather_view(request):
    weather_data = None
    error = None

    if request.method == "POST":
        city = request.POST.get('city')

        API_KEY = "dbccd870c1d7f12e1306571ea23707fe"
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)
        data = response.json()

        if data.get("cod") != 200:
            error = "City not found. Please enter a valid city name."
        else:
            weather_data = {
                "city": city,
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "wind_speed": data["wind"]["speed"],
                "description": data["weather"][0]["description"]
            }

    return render(request, "index.html", {"weather": weather_data, "error": error})
