# 🎓 Student Performance Management System (Django)

A simple and clean Django-based web application to manage students, their details, marks, and performance reports.  
Built using Django Fundamentals — Models, Views, Templates, Forms, Static/Media handling, and URL routing.

---

## 📌 Features

- Add, update, delete student records  
- Upload student photos (Media Files Handling)  
- Marks/Performance tracking  
- Dynamic templates using Django template engine  
- Basic CRUD operations  
- Organized project structure (apps + urls)  
- Admin panel integration  
- Django forms (ModelForm) for student input  
- Static files + media setup  
- Clean UI (Bootstrap or custom HTML/CSS)

---

## 🧱 Tech Stack

- **Backend:** Django (Python)
- **Database:** SQLite (default)
- **Frontend:** HTML, CSS, Bootstrap (optional)
- **Tools:** Git, GitHub

---

## 🚀 Install & Run Locally

### 1️⃣ Clone the repository
```bash
git clone https://github.com/YOUR-USERNAME/student-performance-system.git
cd student-performance-system
```
### 2️⃣ Create virtual environment
```
python -m venv venv
```
Activate:
**Windows**
```
venv\Scripts\activate
```
**Linux/Mac:**
```
source venv/bin/activate
```
### 3️⃣ Install dependencies
```
pip install -r requirements.txt
```
### 4️⃣ Apply migrations
```
python manage.py migrate

```
### 5️⃣ Run server
```
python manage.py runserver
```
Now open:
👉 http://127.0.0.1:8000/

### 📁 Project Structure
```
student_system/
│── students/           # Main Django app
│── student_system/     # Project settings
│── templates/          # HTML templates
│── media/              # Student images (ignored in git)
│── static/             # CSS/JS (optional)
│── manage.py
│── requirements.txt
└── README.md
```
### 🔒 Environment Variables
Create .env:
```
SECRET_KEY=your-secret-key
DEBUG=True
```
### 🛠 Admin Access
Create superuser:
```
python manage.py createsuperuser
```
Admin panel:
👉 http://127.0.0.1:8000/admin/

