from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from models import db, Task, Employee

tasks = Blueprint("tasks", __name__)

@tasks.route("/tasks", methods=["POST"])
@login_required
def create_task():
    data = request.json
    employee = Employee.query.get_or_404(data["employee_id"])

    if employee.user_id != current_user.id:
        return jsonify({"error": "No autorizado"}), 403

    task = Task(title=data["title"], employee=employee)
    db.session.add(task)
    db.session.commit()
    return jsonify({"message": "Tarea creada"})

@tasks.route("/tasks/<int:id>", methods=["PUT"])
@login_required
def update_task(id):
    task = Task.query.get_or_404(id)
    task.completed = request.json.get("completed", task.completed)
    db.session.commit() 
    return jsonify({"message": "Tarea actualizada"})

@tasks.route("/tasks/<int:id>", methods=["DELETE"])
@login_required
def delete_task(id):
    task = Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    return jsonify({"message": "Tarea eliminada"})
