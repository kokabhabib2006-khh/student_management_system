# Student Management System

A beginner-friendly Flask application for the SCAD combined lab assignment.

## Requirements
- Python 3.10 or newer
- pip

## Setup on Windows
1. Open this folder in VS Code.
2. Open Terminal > New Terminal.
3. Create a virtual environment: `python -m venv venv`
4. Activate it: `venv\Scripts\activate`
5. Install Flask: `pip install -r requirements.txt`
6. Run the app: `python app.py`
7. Open `http://127.0.0.1:5000` in your browser.

## API endpoints
- `GET /students` - list students
- `POST /students` - create student (JSON: `{"name":"Ali","mark":85}`)
- `PUT /students/1` - update student (JSON: `{"name":"Ali Khan","mark":90}`)
- `DELETE /students/1` - delete student
- `GET /process?mode=sequential`
- `GET /process?mode=threading`
- `GET /process?mode=asyncio`

## Grade thresholds
- A: 80-100
- B: 70-79
- C: 60-69
- D: 50-59
- F: 0-49

## Run tests
`python -m unittest discover -s tests -v`

Student records are stored in memory for this lab demonstration. They reset when the Flask server restarts.Feature branch work completed.
Project status: Student Management System completed.