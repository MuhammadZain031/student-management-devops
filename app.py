import os
import sqlite3
import re

from flask import Flask, flash, redirect, render_template, request, url_for

from config import Config


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_object(Config)

    if test_config:
        app.config.update(test_config)

    database = app.config["DATABASE"]

    def get_db():
        directory = os.path.dirname(database)
        if directory:
            os.makedirs(directory, exist_ok=True)
        connection = sqlite3.connect(database)
        connection.row_factory = sqlite3.Row
        return connection

    def init_db():
        db = get_db()
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                roll_number TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL UNIQUE,
                department TEXT NOT NULL,
                semester INTEGER NOT NULL CHECK (semester BETWEEN 1 AND 8)
            )
            """
        )
        db.commit()
        db.close()

    def validate_student(full_name, roll_number, email, department, semester):
        errors = []
        if not full_name or len(full_name.strip()) < 2:
            errors.append("Full name must contain at least 2 characters.")
        if not roll_number or len(roll_number.strip()) < 2:
            errors.append("Roll number is required.")
        if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email or ""):
            errors.append("Enter a valid email address.")
        if not department:
            errors.append("Department is required.")
        try:
            semester_number = int(semester)
            if semester_number < 1 or semester_number > 8:
                errors.append("Semester must be between 1 and 8.")
        except (TypeError, ValueError):
            errors.append("Semester must be a number between 1 and 8.")
            semester_number = None
        return errors, semester_number

    init_db()

    @app.route("/")
    def index():
        db = get_db()
        students = db.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
        db.close()
        return render_template("index.html", students=students)

    @app.route("/students/add", methods=["GET", "POST"])
    def add_student():
        if request.method == "POST":
            values = {
                "full_name": request.form.get("full_name", "").strip(),
                "roll_number": request.form.get("roll_number", "").strip(),
                "email": request.form.get("email", "").strip().lower(),
                "department": request.form.get("department", "").strip(),
                "semester": request.form.get("semester", ""),
            }
            errors, semester_number = validate_student(**values)
            if not errors:
                db = get_db()
                try:
                    db.execute(
                        "INSERT INTO students (full_name, roll_number, email, department, semester) VALUES (?, ?, ?, ?, ?)",
                        (values["full_name"], values["roll_number"], values["email"], values["department"], semester_number),
                    )
                    db.commit()
                    flash("Student added successfully.", "success")
                    return redirect(url_for("index"))
                except sqlite3.IntegrityError:
                    errors.append("Roll number or email already exists.")
                finally:
                    db.close()
            for error in errors:
                flash(error, "danger")
            return render_template("add_student.html", student=values)
        return render_template("add_student.html", student={})

    @app.route("/students/<int:student_id>/edit", methods=["GET", "POST"])
    def edit_student(student_id):
        db = get_db()
        student = db.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
        if student is None:
            db.close()
            flash("Student not found.", "danger")
            return redirect(url_for("index"))

        if request.method == "POST":
            values = {
                "full_name": request.form.get("full_name", "").strip(),
                "roll_number": request.form.get("roll_number", "").strip(),
                "email": request.form.get("email", "").strip().lower(),
                "department": request.form.get("department", "").strip(),
                "semester": request.form.get("semester", ""),
            }
            errors, semester_number = validate_student(**values)
            if not errors:
                try:
                    db.execute(
                        "UPDATE students SET full_name=?, roll_number=?, email=?, department=?, semester=? WHERE id=?",
                        (values["full_name"], values["roll_number"], values["email"], values["department"], semester_number, student_id),
                    )
                    db.commit()
                    db.close()
                    flash("Student updated successfully.", "success")
                    return redirect(url_for("index"))
                except sqlite3.IntegrityError:
                    errors.append("Roll number or email already exists.")
            db.close()
            for error in errors:
                flash(error, "danger")
            return render_template("edit_student.html", student=values)

        db.close()
        return render_template("edit_student.html", student=student)

    @app.route("/students/<int:student_id>/delete", methods=["POST"])
    def delete_student(student_id):
        db = get_db()
        student = db.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
        if student:
            db.execute("DELETE FROM students WHERE id = ?", (student_id,))
            db.commit()
            flash("Student deleted successfully.", "success")
        else:
            flash("Student not found.", "danger")
        db.close()
        return redirect(url_for("index"))

    @app.route("/health")
    def health():
        try:
            db = get_db()
            db.execute("SELECT 1").fetchone()
            db.close()
            return {"status": "healthy", "database": "connected"}, 200
        except sqlite3.Error:
            return {"status": "unhealthy", "database": "disconnected"}, 503

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
