import os
import json
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Flask app setup
app = Flask(__name__, static_folder="../frontend", static_url_path="")
CORS(app)

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

TASKS_FILE = "tasks.json"

# ----------------- Helpers -----------------
def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# ----------------- Routes -----------------
# Serve frontend
@app.route("/")
def serve_index():
    return send_from_directory(app.static_folder, "index.html")

@app.route("/<path:path>")
def serve_static(path):
    return send_from_directory(app.static_folder, path)

# Get all tasks
@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(load_tasks())

# Add a task
@app.route("/tasks", methods=["POST"])
def add_task():
    task = request.json.get("task")
    if not task:
        return jsonify({"error": "Task is required"}), 400
    tasks = load_tasks()
    tasks.append({"task": task, "completed": False})
    save_tasks(tasks)
    return jsonify(tasks)

# Delete a task
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    tasks = load_tasks()
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
        save_tasks(tasks)
    return jsonify(tasks)

# Toggle completion
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def toggle_task(task_id):
    tasks = load_tasks()
    if 0 <= task_id < len(tasks):
        tasks[task_id]["completed"] = not tasks[task_id]["completed"]
        save_tasks(tasks)
    return jsonify(tasks)

# Generate AI recommendations
@app.route("/generate", methods=["POST"])
def generate_tasks():
    user_tasks = [t["task"] for t in load_tasks()]
    prompt = (
        "You are an AI task recommender. Based on these tasks: "
        + ", ".join(user_tasks)
        + ". Suggest 3 short, clear next tasks."
    )
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(prompt)

    # Clean up Gemini response
    recommendations = [
        line.strip("-• ").strip()
        for line in response.text.split("\n")
        if line.strip()
    ]
    return jsonify({"recommendations": recommendations})

# Summary + Motivation
@app.route("/summary", methods=["GET"])
def summary():
    tasks = load_tasks()
    completed = sum(1 for t in tasks if t["completed"])
    total = len(tasks)
    motivation = "Great job! Keep pushing! 🚀" if completed < total else "You finished everything! 🎉"
    return jsonify({
        "summary": f"{completed}/{total} tasks completed.",
        "motivation": motivation
    })

# ----------------- Run -----------------
if __name__ == "__main__":
    app.run(debug=True)
