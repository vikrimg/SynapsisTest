from flask import Flask
from dotenv import load_dotenv
import os
app = Flask(__name__)

from function.function import readDB, createDB, updateDB, deleteDB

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

if __name__ == '__main__':
    port = int(os.getenv("port",8080))

    app.run(debug=True, port=port)
