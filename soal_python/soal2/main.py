from flask import Flask
import requests
# from time
app = Flask(__name__)

Api_Key = ""
lat = -6.2146
lon = 106.8451

def get_weather(lat, lon, API_key):
    url = "https://api.openweathermap.org/data/3.0/onecall?lat={lat}&lon={lon}&exclude=minutely,hourly,daily,alerts&appid={API_key}"
    response = requests.get(url)
    temp = 0
    humidity = 0
    data = response.json()

    if response.status_code == 200:
        temp = data["current"]["temp"]
        humidity = data["current"]["temp"]
    else:
        print(f"❌ Gagal mengambil data: {data.get('message', 'Unknown error')}")
    print(temp)
    print(humidity)

def main():
    print("program started")
    get_weather(lat, lon, Api_Key)


if __name__=="__main__":
    main()