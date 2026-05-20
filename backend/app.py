from flask import Flask, request, jsonify, render_template, session
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)

app.secret_key = "taskflowsecret"

CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

db = SQLAlchemy(app)


# ================= USER TABLE =================

class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(100), unique=True)

    password = db.Column(db.String(100))


# ================= TASK TABLE =================

class Task(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200))

    completed = db.Column(db.Boolean, default=False)

    important = db.Column(db.Boolean, default=False)

    category = db.Column(db.String(100))

    deadline = db.Column(db.String(100))

    username = db.Column(db.String(100))


# ================= CREATE DATABASE =================

with app.app_context():
    db.create_all()


# ================= WEBSITE PAGES =================

@app.route("/")
def home():

    return render_template("register.html")


@app.route("/loginpage")
def login_page():

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():

    return render_template("dashboard.html")


# ================= REGISTER =================

@app.route("/register", methods=["POST"])
def register():

    data = request.json

    user = User(

        username=data["username"],

        password=data["password"]
    )

    db.session.add(user)

    db.session.commit()

    return jsonify({
        "message": "User Registered"
    })


# ================= LOGIN =================

@app.route("/login", methods=["POST"])
def login():

    data = request.json

    username = data.get("username")

    password = data.get("password")

    user = User.query.filter_by(

        username=username,

        password=password

    ).first()

    if user:

        session["username"] = username

        return jsonify({
            "message": "Login Success"
        }), 200

    return jsonify({
        "message": "Invalid Credentials"
    }), 401


# ================= GET TASKS =================

@app.route("/tasks", methods=["GET"])
def get_tasks():

    tasks = Task.query.filter_by(
        username=session["username"]
    ).all()

    result = []

    for task in tasks:

        result.append({

            "id": task.id,

            "title": task.title,

            "completed": task.completed,

            "important": task.important,

            "category": task.category,

            "deadline": task.deadline
        })

    return jsonify(result)


# ================= ADD TASK =================

@app.route("/tasks", methods=["POST"])
def add_task():

    data = request.json

    username = session.get("username")

    if not username:

        return jsonify({
            "message":"User not logged in"
        }), 401

    task = Task(

        title=data.get("title"),

        category=data.get("category"),

        deadline=data.get("deadline"),

        important=data.get("important"),

        username=username
    )

    db.session.add(task)

    db.session.commit()

    return jsonify({
        "message":"Task Added"
    }), 200

    db.session.add(task)

    db.session.commit()

    return jsonify({
        "message": "Task Added"
    })


# ================= UPDATE TASK =================

@app.route("/tasks/<int:id>", methods=["PUT"])
def update_task(id):

    task = Task.query.get(id)

    task.completed = not task.completed

    db.session.commit()

    return jsonify({
        "message": "Updated"
    })


# ================= DELETE TASK =================

@app.route("/tasks/<int:id>", methods=["DELETE"])
def delete_task(id):

    task = Task.query.get(id)

    db.session.delete(task)

    db.session.commit()

    return jsonify({
        "message": "Deleted"
    })


# ================= RUN APP =================

if __name__ == "__main__":

    app.run(debug=True)