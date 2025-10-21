# 🌦️ Weather Web App

A simple Flask-based web application that allows users to check the current weather conditions for any city using the **OpenWeather API**. This app fetches real-time weather data and displays temperature (in °C), "feels like" temperature, and weather description.

## 🚀 Features
- Search for weather by city name  
- Fetches live data from OpenWeather API  
- Displays current weather condition and temperature  
- Automatically converts temperature from Kelvin to Celsius  
- Uses `.env` file for secure API key storage  
- Clean and minimal responsive UI  

## 🧠 Tech Stack
- Python 3  
- Flask  
- HTML / CSS  
- OpenWeather API  
- python-dotenv  

## ⚙️ Installation & Setup

1. Clone this repository:
   ```bash
   git clone https://github.com/<your-username>/weather-web-app.git
   cd weather-web-app/Project
   ```

2. Create a virtual environment:
   ```bash
   python3 -m venv .venv
   ```

3. Activate the virtual environment:
   ```bash
   source .venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install flask python-dotenv requests
   ```

5. Create a `.env` file inside the project folder and add your OpenWeather API key:
   ```bash
   WEATHER_APP_API_KEY=put_your_api_key_here
   ```

6. Run the Flask app:
   ```bash
   flask --app app run
   ```

7. Visit in your browser:
   ```
   http://127.0.0.1:5000
   ```

## 🧩 Project Structure
```
weather-web-app/
│
├── Project/
│   ├── app.py                # Main Flask app
│   ├── .env                  # Stores your API key (not pushed to GitHub)
│   ├── static/
│   │   └── style.css         # Styling for the app
│   ├── templates/
│   │   └── index.html        # HTML template
│   ├── .venv/                # Virtual environment (ignored by Git)
│   ├── README.md
│   └── .gitignore
```

## 🔑 Environment Variables
| Variable | Description |
|-----------|--------------|
| `WEATHER_APP_API_KEY` | Your API key from [OpenWeatherMap](https://openweathermap.org/api) |

**Note:** Never commit your `.env` file or API key to GitHub. The `.gitignore` already excludes it.

## 🧠 How It Works
1. User inputs a city name and submits the form.  
2. The app uses the OpenWeather **Geocoding API** to get the city’s latitude and longitude.  
3. Those coordinates are passed to the **Weather API** endpoint to fetch live weather data.  
4. Temperature values (originally in Kelvin) are converted to Celsius before being displayed.

## 🧾 Example Output
```
Weather in Lagos, NG is broken clouds currently.
Temperature: 24.28°C (Feels like 25.05°C)
```

## 💻 Author
**Divine Chendo (@galaxyjudge)**  
💡 Built with Python, Flask, and OpenWeather API  

## 📜 License

This project is licensed under the **MIT License** — you’re free to use and modify it.
I will appreciate if you can give a review of this project.
Updates to this will come soon.
