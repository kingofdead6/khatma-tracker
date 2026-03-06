from flask import Flask, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)

# Enable CORS
CORS(app)

API_URL = "https://api.alquran.cloud/v1/quran/quran-uthmani"

@app.route("/api/quran")
def get_quran():
    res = requests.get(API_URL)
    data = res.json()
    return jsonify(data["data"]["surahs"])

if __name__ == "__main__":
    app.run(debug=True)