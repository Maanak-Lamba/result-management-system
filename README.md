# Result Management System (Python + MySQL + Tkinter)

A GUI-based Result Management System built using **Python**, **Tkinter**, and **MySQL**.
This project allows teachers to manage student academic records and students to view their results.

---

## ✨ Features
- Student login to view results
- Teacher login to:
  - Insert student records
  - Update records
  - Delete records
- Percentage calculation
- MySQL database integration
- Simple Tkinter-based GUI

---

## 🛠 Tech Stack
- Python
- Tkinter
- MySQL
- mysql-connector-python

---

## ⚙️ Setup Instructions

### 1️⃣ Install Python
Download and install Python from:
https://www.python.org/downloads/

### Install python required package
python -m pip install mysql-connector-python

⚠️ Make sure to **check “Add Python to PATH”** during installation.

---

### 2️⃣ Install MySQL Server
Download MySQL Installer:
https://dev.mysql.com/downloads/installer/

During setup:
- Choose **Developer Default**
- Set root password (example used below: `root`)
- Keep port **3306**

---
### Teacher login : admin \ pass-admin

### 3️⃣ Create Database & Table
Open **MySQL Workbench** or **MySQL Command Line Client**  
Run the SQL file:

```sql
SOURCE database.sql;
