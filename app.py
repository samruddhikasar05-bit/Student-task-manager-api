from flask import Flask, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["student_db"]
tasks = db["tasks"]

# Home route
@app.route('/')
def home():
    return "Student Task Manager REST API is running"

# Create task
@app.route('/tasks', methods=['POST'])
def create_task():
    data = request.json
    task = {
        "title": data.get("title"),
        "description": data.get("description"),
        "status": "pending"
    }
    tasks.insert_one(task)
    return jsonify({"message": "Task created successfully"}), 201

# Get all tasks
@app.route('/tasks', methods=['GET'])
def get_tasks():
    all_tasks = []
    for task in tasks.find():
        task["_id"] = str(task["_id"])
        all_tasks.append(task)
    return jsonify(all_tasks)

# Update task
@app.route('/tasks/<title>', methods=['PUT'])
def update_task(title):
    tasks.update_one(
        {"title": title},
        {"$set": {"status": "completed"}}
    )
    return jsonify({"message": "Task updated successfully"})

# Delete task
@app.route('/tasks/<title>', methods=['DELETE'])
def delete_task(title):
    tasks.delete_one({"title": title})
    return jsonify({"message": "Task deleted successfully"})

if __name__ == '__main__':
    app.run(debug=True)
