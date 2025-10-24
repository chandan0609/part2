from flask import Flask, request
from flask_restful import Api, Resource

app = Flask(__name__)
api = Api(app)

# In-memory store
employees = []
current_id = 1


def find_employee(emp_id):
    for emp in employees:
        if emp["id"] == emp_id:
            return emp
    return None


class EmployeeList(Resource):
    def get(self):
        return employees, 200  # ✅ Return list directly

    def post(self):
        global current_id
        data = request.get_json()
        new_employee = {
            "id": current_id,
            "name": data["name"],
            "role": data["role"],
            "salary": data["salary"]
        }
        employees.append(new_employee)
        current_id += 1
        return new_employee, 201  # ✅ Return dict directly


class EmployeeDetail(Resource):
    def get(self, emp_id):
        emp = find_employee(emp_id)
        if emp:
            return emp, 200  # ✅ Return dict directly
        return {"error": "Employee not found"}, 404

    def put(self, emp_id):
        emp = find_employee(emp_id)
        if not emp:
            return {"error": "Employee not found"}, 404

        data = request.get_json()
        emp.update({
            "name": data.get("name", emp["name"]),
            "role": data.get("role", emp["role"]),
            "salary": data.get("salary", emp["salary"]),
        })
        return emp, 200

    def delete(self, emp_id):
        emp = find_employee(emp_id)
        if emp:
            employees.remove(emp)
            return '', 204
        return {"error": "Employee not found"}, 404


# Register routes
api.add_resource(EmployeeList, "/employees/")
api.add_resource(EmployeeDetail, "/employees/<int:emp_id>/")

if __name__ == "__main__":
    app.run(debug=True)
