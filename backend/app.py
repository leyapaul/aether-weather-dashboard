import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

API_KEY = "YOURAPIKEY"

@app.route("/api/weather")
def weather():
    city = request.args.get("city")
    if not city:
        return jsonify({"message": "City is required"})
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    res = requests.get(url)
    data = res.json()
    
    if data.get("cod") != 200:
        return jsonify({"message": "City not found"})
    
    return jsonify({
        "temp": data["main"]["temp"],
        "condition": data["weather"][0]["main"],
        "humidity": data["main"]["humidity"],
        "wind": data["wind"]["speed"],
        "feels_like": data["main"]["feels_like"]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)