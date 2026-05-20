from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

tasks = []

@app.route("/")
def home():
    return "Server Running"

@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)

@app.route("/tasks", methods=["POST"])
def add_task():

    data = request.json

    tasks.append(data)

    return jsonify({"message":"Task Added"})

if __name__ == "__main__":
    app.run(debug=True)