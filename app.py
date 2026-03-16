from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
import os
from ocr import extract_salary
from models import db, Customer, Loan

app = Flask(__name__)
app.secret_key = "super_secret_key"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["UPLOAD_FOLDER"] = "uploads"

db.init_app(app)

with app.app_context():
    db.create_all()

os.makedirs("uploads", exist_ok=True)

# 🔐 Admin Credentials
ADMIN_USERNAME = "dinesh"
ADMIN_PASSWORD_HASH = generate_password_hash("1234")

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html")

# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == ADMIN_USERNAME and check_password_hash(ADMIN_PASSWORD_HASH, password):
            session["admin"] = True
            return redirect(url_for("dashboard"))
        else:
            return render_template("login.html", error="Invalid Credentials")

    return render_template("login.html")

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect(url_for("login"))

# ---------------- PROCESS LOAN ----------------
@app.route("/upload", methods=["POST"])
def upload():

    name = request.form.get("name")
    phone = request.form.get("phone")
    interest_percent = float(request.form.get("interest"))
    file = request.files["image"]

    if file:
        path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(path)

        salary, text = extract_salary(path)

        loan_amount = salary * 2
        interest_amount = round(loan_amount * (interest_percent / 100))

        customer = Customer(name=name, phone=phone, salary=salary)
        db.session.add(customer)
        db.session.commit()

        loan = Loan(
            customer_id=customer.id,
            amount=loan_amount,
            interest=interest_amount,
            interest_rate=interest_percent,
            status="active"
        )

        db.session.add(loan)
        db.session.commit()

        return render_template(
            "result.html",
            name=name,
            salary=salary,
            loan=loan_amount,
            profit=interest_amount,
            interest=interest_percent,
            text=text
        )

    return "No file uploaded"

# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if not session.get("admin"):
        return redirect(url_for("login"))

    customers = Customer.query.all()
    loans = Loan.query.all()

    total_customers = Customer.query.count()
    total_loans = sum(loan.amount for loan in loans)
    total_profit = sum(loan.interest for loan in loans)

    active_loans = Loan.query.filter_by(status="active").count()
    completed_loans = Loan.query.filter_by(status="completed").count()

    return render_template(
        "dashboard.html",
        customers=customers,
        loans=loans,
        total_customers=total_customers,
        total_loans=total_loans,
        total_profit=total_profit,
        active_loans=active_loans,
        completed_loans=completed_loans
    )

# ---------------- COMPLETE LOAN ----------------
@app.route("/complete/<int:loan_id>")
def complete_loan(loan_id):
    if not session.get("admin"):
        return redirect(url_for("login"))

    loan = Loan.query.get(loan_id)
    if loan:
        loan.status = "completed"
        db.session.commit()

    return redirect(url_for("dashboard"))

# ---------------- DELETE LOAN ----------------
@app.route("/delete/<int:loan_id>")
def delete_loan(loan_id):
    if not session.get("admin"):
        return redirect(url_for("login"))

    loan = Loan.query.get(loan_id)
    if loan:
        db.session.delete(loan)
        db.session.commit()

    return redirect(url_for("dashboard"))

if __name__ == "__main__":
    app.run(debug=True)