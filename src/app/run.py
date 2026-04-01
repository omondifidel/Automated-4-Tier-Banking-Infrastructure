from flask import Flask, jsonify
from flask_cors import CORS # This allows the Web Tier to talk to the App Tier
import psycopg2

app = Flask(__name__)
CORS(app) # Very important for cross-server communication!

# Database connection details
DB_HOST = "192.168.56.40"
DB_NAME = "skybank"
DB_USER = "bankadmin"
DB_PASS = "securepass"

@app.route('/')
def home():
    return jsonify({"message": "Hello! The Sky Bank App Server is officially ONLINE.", "status": "Connected"})

@app.route('/db-test')
def test_db():
    try:
        conn = psycopg2.connect(host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASS)
        return jsonify({"database_status": "Success! The Brain is talking to the Vault (DB)."})
    except Exception as e:
        return jsonify({"database_status": "Failed", "error": str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)