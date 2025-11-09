"""
Name: Isaac Jacques
Date: 11-02-25
Assignment: Module10 flask site
Due Date:11-02-25
About this project:
Assumptions: NA
All work below was performed by Isaac Jacques """
from typing import List
import sqlite3
from pathlib import Path
from flask import Flask, g, render_template, request

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "employees.db"

def get_db():
    if "db" not in g:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        g.db = conn
    return g.db

@app.teardown_appcontext
def close_db(exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()

def init_db():
    first_time = not DB_PATH.exists()
    db = sqlite3.connect(DB_PATH)
    db.execute("PRAGMA foreign_keys = ON;")
    db.executescript(
        '''
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            phone TEXT NOT NULL,
            security_level INTEGER NOT NULL CHECK (security_level BETWEEN 1 AND 3),
            login_password TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS emp_pay_raises (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            emp_id INTEGER NOT NULL,
            pay_raise_date TEXT NOT NULL,
            raise_amt REAL NOT NULL,
            FOREIGN KEY (emp_id) REFERENCES employees(id) ON DELETE CASCADE
        );
        '''
    )
    if first_time:
        employees = [
            ("PDiana", 34, "123-675-7645", 1, "test123"),
            ("TJones", 68, "895-345-6523", 2, "test123"),
            ("AMath", 29, "428-197-3967", 3, "test123"),
            ("BSmith", 37, "239-567-3498", 2, "test123"),
        ]
        db.executemany(
            "INSERT INTO employees (name, age, phone, security_level, login_password) VALUES (?, ?, ?, ?, ?)",
            employees,
        )
        pay_raises = [
            (1, "2020-01-11", 213.77),
            (2, "2022-04-17", 37.33),
            (3, "2024-09-21", 1324.98),
            (1, "2025-01-31", 67.99),
        ]
        db.executemany(
            "INSERT INTO emp_pay_raises (emp_id, pay_raise_date, raise_amt) VALUES (?, ?, ?)",
            pay_raises,
        )
    db.commit()
    db.close()

def is_int(s):
    try:
        int(s)
        return True
    except (TypeError, ValueError):
        return False

def validate_employee_form(form):
    errors: List[str] = []
    name = (form.get("name") or "").strip()
    age = (form.get("age") or "").strip()
    phone = (form.get("phone") or "").strip()
    security = (form.get("security_level") or "").strip()
    password = (form.get("login_password") or "").strip()

    if not name:
        errors.append("You can not enter in an empty name")

    #age is a whole number > 0 and < 121
    if not is_int(age):
        errors.append("The Age must be a whole number greater than 0 and less than 121.")
    else:
        age_val = int(age)
        if not (0 < age_val < 121):
            errors.append("The Age must be a whole number greater than 0 and less than 121.")

    if not phone:
        errors.append("You can not enter in an empty phone number")

    # Security level is numeric between 1 and 3 
    if not is_int(security):
        errors.append("The SecurityLevel must be a numeric between 1 and 3.")
    else:
        sec_val = int(security)
        if not (1 <= sec_val <= 3):
            errors.append("The SecurityLevel must be a numeric between 1 and 3.")

    if not password:
        errors.append("You can not enter in an empty pwd")

    return (len(errors) == 0, errors)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/enternew")
def enternew():
    return render_template("enternew.html")

@app.route("/addrec", methods=["POST"])
def addrec():
    ok, errors = validate_employee_form(request.form)
    if not ok:
        msg = "Query Result :\n" + "\n".join(errors)
        return render_template("result.html", msg=msg)

    db = get_db()
    db.execute(
        "INSERT INTO employees (name, age, phone, security_level, login_password) VALUES (?, ?, ?, ?, ?)",
        (
            request.form["name"].strip(),
            int(request.form["age"]),
            request.form["phone"].strip(),
            int(request.form["security_level"]),
            request.form["login_password"].strip(),
        ),
    )
    db.commit()
    msg = "Query Result : Record successfully added"
    return render_template("result.html", msg=msg)

@app.route("/list")
def list_employees():
    db = get_db()
    rows = db.execute(
        "SELECT name, age, phone, security_level, login_password FROM employees ORDER BY id ASC"
    ).fetchall()
    return render_template("list.html", rows=rows)

@app.route("/listPayRaises")
def list_pay_raises():
    db = get_db()
    rows = db.execute(
        "SELECT id as pay_raise_id, emp_id, pay_raise_date, raise_amt FROM emp_pay_raises ORDER BY id ASC"
    ).fetchall()
    return render_template("list_pay_raises.html", rows=rows)

@app.route("/result")
def result_page():
    return render_template("result.html", msg="Nothing to show yet. Try adding a new employee.")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)