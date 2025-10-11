import mysql.connector
import random
import string
import requests
import json
import time
import os

db_config = {
    'host':'localhost',
    'user':'root',
    'password':'',
    'database':'projectdb'
}

def connectDB(config):
    return mysql.connector.connect(**config)

def createDB(table_name):
    conn = None
    cursor = None
    try:
        conn = connectDB(db_config)
        cursor = conn.cursor()

        # Generate data random: NODE-xxxxx
        random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
        data_value = f"NODE-{random_str}"

        # Query insert
        query = f"INSERT INTO {table_name} (id, updated_at) VALUES (%s, NOW())"
        cursor.execute(query, (data_value,))
        conn.commit()

        data = readDB(table_name)

        # Kembalikan hasil JSON
        return {
            'status': 'succeed',
            'message': 'Data inserted successfully',
            'data': data
        }
    
    except mysql.connector.Error as err:
        return {
            'status': 'Failed', 
            'message': str(err)
        }

    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()    

def readDB(table_name):

    try:
        conn = connectDB(db_config)
        cursor = conn.cursor(dictionary=True)

        query = f"SELECT * From {table_name}"
        cursor.execute(query)
        result = cursor.fetchall()
        return result
    
    except mysql.connector.Error as err:
        return {'error': str(err)}
    
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

def updateDB(table_name, id):
    db = connectDB(db_config)
    cursor = db.cursor()

    sql = f"UPDATE {table_name} SET updated_at = NOW() WHERE id = %s"
    val = (id,)
    cursor.execute(sql, val)
    db.commit()
    affected = cursor.rowcount
    db.close()

    if affected > 0:
        return {
            "status": "succeed",
            "message": f"Node id : {id} is successfully updated",
            "data": readDB(table_name)
        }
    else:
        return {
            "status": "fail",
            "message": f"Node id {id} : not found",
            "data": readDB(table_name)
        }

def deleteDB(table_name, id):
    try:
        conn = connectDB(db_config)
        cursor = conn.cursor()

        # Hapus baris berdasarkan id
        sql = f"DELETE FROM {table_name} WHERE id = %s"
        val = (id,)
        cursor.execute(sql, val)
        conn.commit()
        affected = cursor.rowcount

        if affected > 0:
            return {
                "status": "succeed",
                "message": f"delete succeed Node id : {id} ",
                "data": readDB(table_name)
            }
        else:
            return {
                "status": "fail",
                "message": f"Node with id {id} : not Found",
                "data": readDB(table_name)
            }

    except mysql.connector.Error as err:
        return {'error': str(err)}

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


#####

def get_weather(lat, lon, key, apiUrl):
    print(f"lat = {lat}, lon {lon}, key = {key}")
    
    url = apiUrl.format(lat=lat, lon=lon, key=key)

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
    
    return {
        "temp" : temp,
        "humidity" : humidity
    }


def jsonMaker(data):
    path = r"C:\Users\Vikri Muhammad Gafar\Documents\project\test\SynapsisTest\soal_python\log"

    os.makedirs(path, exist_ok=True)

    file_Path = os.path.join(path, "data_weather.json")

    with open(file_Path, "w") as file:
        json.dump(data, file, indent=4)
    

def weatherInterval(interval, lat, lon, api_key, api_url):
    print(f"Timer Started with interval {interval} second")
    try:
        while True:
            api_data = get_weather(lat, lon, api_key, api_url)
            temp = api_data["temp"]
            humidity = api_data["humidity"]
            
            print(f"Suhu : {temp} °C")
            print(f"Humidity : {humidity}%")
            print("-" * 30)
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\ntimer has Stopped!")