from flask import Flask
import requests
import time
# import threading
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv
import os
import json

Jakarta_timezone = timezone(timedelta(hours=7)) 
app = Flask(__name__)

dotenv_path = r"C:\Users\Vikri Muhammad Gafar\Documents\project\test\SynapsisTest\soal_python\soal2\.env"
load_dotenv(dotenv_path)

ApiKey = os.getenv("api_key") #env
lat = os.getenv("lat")  #env
lon = os.getenv("lon")  #env

def get_weather(lat, lon, key):
    print(f"lat = {lat}, lon {lon}, key = {key}")
    url_temp = os.getenv("api_url")
    print(url_temp)

    url = url_temp.format(lat=lat, lon=lon, key=key)
    
    print(f"url : {url}")

    # url = "https://api.openweathermap.org/data/2.5/weather?lat=-6.2146&lon=106.8451&appid=b6e162274c61febbff4ed44c55e466f4"

    response = requests.get(url)
    temp = 0
    humidity = 0
    data = response.json()

    if response.status_code == 200:
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
    else:
        print(f"❌ Gagal mengambil data: {data.get('message', 'Unknown error')}")
    
    data = {
        temp : temp,
        humidity : humidity
    }
    return data


    # jsonMaker(data)
    
    # print(temp)
    # print(humidity)

def jsonMaker(data):
    path = r"C:\Users\Vikri Muhammad Gafar\Documents\project\test\SynapsisTest\soal_python\log"

    os.makedirs(path, exist_ok=True)

    file_Path = os.path.join(path, "data_weather.json")

    with open(file_Path, "w") as file:
        json.dump(data, file, indent=4)
    

def timer_func(interval):
    print(f"Timer Started with interval {interval} second")
    try:
        while True:
            get_weather(lat, lon, ApiKey)
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\ntimer has Stopped!")
def main():
    print("program started")

    interval = float(input("enter weather interval in second : "))

    timer_func(interval)
    # timer_thread = threading.Thread(target=timer_func, args=(interval,))
    # timer_thread.start()
    # timer_thread.join()

    # get_weather(lat, lon, Api_Key)


if __name__=="__main__":
    main()