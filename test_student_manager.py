
from student_manager import add_student, search_student, update_student, delete_student, students

def setup_function():
    students.clear()

def test_add_student_success():
    result = add_student("S001", "Niran", "Computer Science", "niran@example.com")
    assert result == "Student added successfully"

def test_add_duplicate_student():
    add_student("S001", "Niran", "Computer Science", "niran@example.com")
    result = add_student("S001", "John", "IT", "john@example.com")
    assert result == "Student ID already exists"

def test_search_student_success():
    add_student("S001", "Niran", "Computer Science", "niran@example.com")
    result = search_student("S001")
    assert result["name"] == "Niran"

def test_update_student_success():
    add_student("S001", "Niran", "Computer Science", "niran@example.com")
    result = update_student("S001", "Niran P", "Cloud Computing", "niranp@example.com")
    assert result == "Student updated successfully"

def test_delete_student_success():
    add_student("S001", "Niran", "Computer Science", "niran@example.com")
    result = delete_student("S001")
    assert result == "Student deleted successfully"
