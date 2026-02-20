from flask import Blueprint, request, jsonify
from models import db, Task
from ai_helper import analyze_task

# Create Blueprint
api = Blueprint("api", __name__)

# ✅ ROOT ROUTE (HEALTH CHECK)
@api.route("/", methods=["GET"])
def home():
    return {"status": "Backend is running successfully"}

# ✅ GET ALL TASKS
@api.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = Task.query.all()
    return jsonify([task.to_dict() for task in tasks])

# ✅ CREATE NEW TASK
@api.route("/tasks", methods=["POST"])
def create_task():
    data = request.json

    title = data.get("title")
    description = data.get("description", "")

    if not title:
        return jsonify({"error": "Title is required"}), 400

    # 🔹 AI ANALYSIS (SAFE)
    ai_result = analyze_task(description)

    # Convert AI result to readable text
    if isinstance(ai_result, dict):
        ai_text = (
            f"Steps:\n" +
            "\n".join(f"- {step}" for step in ai_result.get("steps", [])) +
            f"\n\nPriority: {ai_result.get('priority', 'Medium')}"
        )
        priority = ai_result.get("priority", "Medium")
    else:
        ai_text = ai_result
        priority = "Medium"

    task = Task(
        title=title,
        description=ai_text,
        priority=priority,
        status="Pending"
    )

    db.session.add(task)
    db.session.commit()

    return jsonify(task.to_dict()), 201

# ✅ MARK TASK AS COMPLETED
@api.route("/tasks/<int:task_id>", methods=["PUT"])
def complete_task(task_id):
    task = Task.query.get_or_404(task_id)
    task.status = "Completed"
    db.session.commit()
    return jsonify(task.to_dict())