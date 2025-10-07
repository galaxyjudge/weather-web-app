#import
from flask import Flask, render_template, request
import requests
import os
from dotenv import load_dotenv

app = Flask(__name__)

load_dotenv()
api_key = os.getenv('WEATHER_APP_API_KEY')

# / route
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        city = request.form["city"]  # get the city input from the form
        print(city)
        weather = get_weather(city)
        #after input has been posted and weather has value
        return render_template("index.html", city = city, weather = weather) 
    #intial template (when weather has no value)
    return render_template("index.html", weather = None)

#geocoding
def get_weather(city):
    res = requests.get(f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={api_key}")
    data = res.json()
    #latitude and longitude accessed from data
    lon = data[0]["lon"]
    lat = data[0]["lat"]
    weather_data = get_api(lon, lat)
    return weather_data

#using api to get weather condition
def get_api(lon, lat):
    res = requests.get(f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}")
    data = res.json()
    #convert kelvin to celsius
    print(data)
    temp = data['main']['temp'] - 273
    temp_feels_like = data['main']['feels_like'] - 273
    data['main']['temp'] = round(temp, 2)
    data['main']['feels_like'] = round(temp_feels_like, 2)
    # print(data)
    return data

