from flask import Flask
from dotenv import load_dotenv
import os
import random
import string
import mysql.connector
app = Flask(__name__)

db_config = {
    'host':'localhost',
    'user':'root',
    'password':'',
    'database':'projectdb'
}

@app.route('/')
def home():
    return "Hello World!"

@app.route('/api/read/node')
def read():
    data = readDB("nodedb")
    return data

@app.route('/api/create/node')
def create():
    output = createDB("nodedb")
    return output

@app.route('/api/update/node/<string:id>', methods=['GET'])
def update(id):
    output = updateDB("nodedb",id)
    return output

@app.route('/api/delete/node/<string:id>', methods=['GET'])
def delete(id):
    output = deleteDB("nodedb",id)
    return output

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

if __name__ == '__main__':
    port = int(os.getenv("port",8080))

    app.run(debug=True, port=port)
