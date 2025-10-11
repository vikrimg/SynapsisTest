from flask import Flask
import requests
import time
# import threading
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv
import os

from function.function import get_weather, weatherInterval

Jakarta_timezone = timezone(timedelta(hours=7)) 
app = Flask(__name__)

dotenv_path = r"C:\Users\Vikri Muhammad Gafar\Documents\project\test\SynapsisTest\soal_python\soal2\.env"
load_dotenv(dotenv_path)

api_key = os.getenv("api_key")
lat = os.getenv("lat")
lon = os.getenv("lon")
api_url = os.getenv("api_url")


def main():
    print("program started")

    interval = float(input("enter weather interval in second : "))

    weatherInterval(interval, lat, lon, api_key, api_url)
    # timer_thread = threading.Thread(target=timer_func, args=(interval,))
    # timer_thread.start()
    # timer_thread.join()

    # get_weather(lat, lon, Api_Key)


if __name__=="__main__":
    main()