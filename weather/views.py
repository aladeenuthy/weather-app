from django.shortcuts import render
import requests


# Create your views here.

def home(request):
    if request.method == "POST":
        url = "http://api.openweathermap.org/data/2.5/weather?q={}&units=metric&appid=12cb531aeaa920cc089229f53649269b"
        city = str(request.POST.get('city', '')).capitalize()
        res = requests.get(url.format(city)).json()
        error_message = ""
        if res["cod"] != 200:
            error_message = "City does not exist"
            return render(request, "weather/weather.html", {"error_message": error_message})
        city_weather = {
            "city": city,
            "temperature": res['main']['temp'],
            "description": res['weather'][0]['description'],
            "icon": res['weather'][0]['icon']
        }
        context = {'city_weather': city_weather}

        return render(request, "weather/weather.html", context)
    return render(request, "weather/weather.html")