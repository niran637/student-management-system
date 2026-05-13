
students = {}

def add_student(student_id, name, course, email):
    if not student_id or not name or not course or not email:
        return "All fields are required"

    if student_id in students:
        return "Student ID already exists"

    students[student_id] = {
        "name": name,
        "course": course,
        "email": email
    }
    return "Student added successfully"

def search_student(student_id):
    return students.get(student_id, "Student not found")

def update_student(student_id, name, course, email):
    if student_id not in students:
        return "Student not found"

    students[student_id] = {
        "name": name,
        "course": course,
        "email": email
    }
    return "Student updated successfully"

def delete_student(student_id):
    if student_id not in students:
        return "Student not found"

    del students[student_id]
    return "Student deleted successfully"

def get_all_students():
    return students
