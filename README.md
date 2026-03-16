# 💼 Loan Management System

A full-stack Loan Management System built using Flask that streamlines loan applications, automates salary verification using OCR, and manages customer data efficiently.

This project demonstrates backend development, database design, file handling, and real-world financial workflow automation.

---

## 🚀 Project Overview

The Loan Management System allows users to:

- Apply for loans
- Upload salary slips
- Automatically extract income details using OCR
- Store and manage customer records
- Evaluate loan eligibility

The system reduces manual verification effort and improves processing efficiency through automation.

---

## 🏗️ Architecture

- MVC-based structure
- Backend: Flask (Python)
- Database: SQLite
- OCR Processing: Tesseract
- Frontend: HTML, CSS (Jinja Templates)

---

## ✨ Key Features

### 🔐 Authentication System
- Secure user login
- Session-based authentication

### 📄 Loan Application Processing
- Customer data capture
- Loan amount and income validation
- Automated eligibility check

### 🤖 OCR-Based Salary Verification
- Upload salary slip images
- Extract salary information using Tesseract OCR
- Reduce manual verification errors

### 🗄️ Database Management
- Structured schema using SQLite
- Persistent storage of user and loan records

### 📊 Dashboard
- View loan details
- Track application status

---

## 🛠️ Tech Stack

| Layer        | Technology Used |
|-------------|-----------------|
| Backend     | Python, Flask |
| Database    | SQLite |
| OCR Engine  | Tesseract OCR |
| Frontend    | HTML, CSS |
| Version Control | Git & GitHub |

---

## 📂 Project Structure
loan-management-system/
│── app.py
│── models.py
│── ocr.py
│── templates/
│── uploads/
│── instance/
│── requirements.txt
│── README.md

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/dineshkarthick008/loan-management-system.git
cd loan-management-system
2️⃣ Create Virtual Environment
python -m venv venv
3️⃣ Activate Virtual Environment
venv\Scripts\activate
4️⃣ Install Dependencies
pip install -r requirements.txt
5️⃣ Run Application
python app.py
http://127.0.0.1:5000/
