
from flask import Flask, request, jsonify
from student_manager import add_student, search_student, update_student, delete_student, get_all_students

app = Flask(__name__)

@app.route("/")
def home():
    return "Student Management System is running successfully"

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(get_all_students())

@app.route("/students", methods=["POST"])
def create_student():
    data = request.json
    result = add_student(
        data.get("student_id"),
        data.get("name"),
        data.get("course"),
        data.get("email")
    )
    return jsonify({"message": result})

@app.route("/students/<student_id>", methods=["GET"])
def get_student(student_id):
    result = search_student(student_id)
    return jsonify({"result": result})

@app.route("/students/<student_id>", methods=["PUT"])
def edit_student(student_id):
    data = request.json
    result = update_student(
        student_id,
        data.get("name"),
        data.get("course"),
        data.get("email")
    )
    return jsonify({"message": result})

@app.route("/students/<student_id>", methods=["DELETE"])
def remove_student(student_id):
    result = delete_student(student_id)
    return jsonify({"message": result})

if __name__ == "__main__":
    app.run(debug=True)
