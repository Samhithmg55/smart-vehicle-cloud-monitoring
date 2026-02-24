
from flask import Flask, request, jsonify, render_template
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="yourpassword",
    database="vehicle_cloud"
)

@app.route('/')
def dashboard():
    return render_template("dashboard.html")

@app.route('/add_data', methods=['POST'])
def add_data():
    data = request.json
    cursor = db.cursor()
    query = "INSERT INTO vehicle_data (speed, fuel_level, engine_temp) VALUES (%s, %s, %s)"
    values = (data['speed'], data['fuel'], data['temp'])
    cursor.execute(query, values)
    db.commit()
    return jsonify({"message": "Data inserted successfully"})

@app.route('/get_data', methods=['GET'])
def get_data():
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM vehicle_data ORDER BY id DESC LIMIT 10")
    result = cursor.fetchall()
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
