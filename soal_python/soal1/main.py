from flask import Flask
from dotenv import load_dotenv
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Hellow World!"

if __name__ == '__main__':
    port = int(os.getenv("port",8080))

    app.run(debug=True, port=port)
