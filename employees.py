from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from models import db, Employee

employees = Blueprint("employees", __name__)

@employees.route("/employees", methods=["POST"])
@login_required
def create_employee():
    data = request.json
    employee = Employee(name=data["name"], owner=current_user)
    db.session.add(employee)
    db.session.commit()
    return jsonify({"message": "Empleado creado"})

@employees.route("/employees", methods=["GET"])
@login_required
def list_employees():
    employees = Employee.query.filter_by(user_id=current_user.id).all()
    return jsonify([{"id": e.id, "name": e.name} for e in employees])

@employees.route("/employees/<int:id>", methods=["DELETE"])
@login_required
def delete_employee(id):
    employee = Employee.query.get_or_404(id)
    if employee.user_id != current_user.id:
        return jsonify({"error": "No autorizado"}), 403
    db.session.delete(employee)
    db.session.commit()
    return jsonify({"message": "Empleado eliminado"})
