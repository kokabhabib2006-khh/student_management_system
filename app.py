"""Flask routes for the Student Management System."""
from flask import Flask, jsonify, render_template, request
from services import (
    calculate_grade, run_processing, STUDENT_NAME_MIN_LENGTH,
    MIN_MARK, MAX_MARK
)

app = Flask(__name__)
students = {}
next_id = 1


@app.get("/")
def home():
    """Display the browser-based student management page."""
    return render_template("index.html")


@app.get("/students")
def get_students():
    """Return all student records as JSON."""
    return jsonify(list(students.values())), 200


@app.post("/students")
def add_student():
    """Create a student after validating the submitted JSON."""
    global next_id
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    mark = data.get("mark")

    if not isinstance(name, str) or len(name.strip()) < STUDENT_NAME_MIN_LENGTH:
        return jsonify({"error": f"Name must contain at least {STUDENT_NAME_MIN_LENGTH} characters."}), 400
    if isinstance(mark, bool) or not isinstance(mark, (int, float)) or not MIN_MARK <= mark <= MAX_MARK:
        return jsonify({"error": f"Mark must be a number from {MIN_MARK} to {MAX_MARK}."}), 400

    student = {"id": next_id, "name": name.strip(), "mark": mark, "grade": calculate_grade(mark)}
    students[next_id] = student
    next_id += 1
    return jsonify(student), 201


@app.put("/students/<int:student_id>")
def update_student(student_id):
    """Update an existing student's name and mark."""
    data = request.get_json(silent=True) or {}
    if student_id not in students:
        return jsonify({"error": "Student not found."}), 404

    name = data.get("name")
    mark = data.get("mark")
    if not isinstance(name, str) or len(name.strip()) < STUDENT_NAME_MIN_LENGTH:
        return jsonify({"error": f"Name must contain at least {STUDENT_NAME_MIN_LENGTH} characters."}), 400
    if isinstance(mark, bool) or not isinstance(mark, (int, float)) or not MIN_MARK <= mark <= MAX_MARK:
        return jsonify({"error": f"Mark must be a number from {MIN_MARK} to {MAX_MARK}."}), 400

    student = {"id": student_id, "name": name.strip(), "mark": mark, "grade": calculate_grade(mark)}
    students[student_id] = student
    return jsonify(student), 200


@app.delete("/students/<int:student_id>")
def delete_student(student_id):
    """Delete a student by ID."""
    if student_id not in students:
        return jsonify({"error": "Student not found."}), 404
    deleted = students.pop(student_id)
    return jsonify({"message": "Student deleted.", "student": deleted}), 200


@app.get("/process")
def process_jobs():
    """Run four independent jobs using the requested execution mode."""
    mode = request.args.get("mode", "sequential").lower()
    if mode not in {"sequential", "threading", "asyncio"}:
        return jsonify({"error": "Mode must be sequential, threading, or asyncio."}), 400
    result = run_processing(mode)
    return jsonify(result), 200


if __name__ == "__main__":
    app.run(debug=True)
