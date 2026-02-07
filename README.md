# Retail Sales & Inventory Management System

A **Django-based web application** designed to manage retail sales, products, and inventory efficiently. This project focuses on core backend concepts such as CRUD operations, database design, and user authentication, making it suitable for real-world business use cases and technical interviews.

---

## Features

* User Authentication (Login & Logout)
* Product Management (Add, Update, Delete products)
* Inventory Tracking
* Sales Records Management
* Admin Dashboard
* Responsive UI using HTML templates
* Secure data handling with Django ORM

---

## Tech Stack

* **Backend:** Python, Django
* **Frontend:** HTML, CSS
* **Database:** SQLite (default Django DB)
* **Version Control:** Git & GitHub

---

## Project Structure

```
retail_project/
│
├── retail_project/      # Main Django project settings
├── app/                # Core application (models, views, urls)
├── templates/           # HTML templates
├── static/              # CSS & static files
├── manage.py
└── README.md
```

---

## Installation & Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/Kaviya-MV/retail-sales-inventory-django.git
   ```

2. **Navigate to the project directory**

   ```bash
   cd retail-sales-inventory-django
   ```

3. **Create a virtual environment (optional but recommended)**

   ```bash
   python -m venv venv
   venv\Scripts\activate   # On Windows
   ```

4. **Install dependencies**

   ```bash
   pip install django
   ```

5. **Run migrations**

   ```bash
   python manage.py migrate
   ```

6. **Start the development server**

   ```bash
   python manage.py runserver
   ```

7. Open your browser and visit:

   ```
   http://127.0.0.1:8000/
   ```

---

## Purpose of the Project

This project was built to:

* Strengthen backend development skills using Django
* Understand real-time inventory and sales workflows
* Practice Git & GitHub version control
* Create an interview-ready portfolio project

---

## Future Enhancements

* Role-based access (Admin / Staff)
* Sales analytics & reports
* REST API integration
* Deployment on cloud platforms

---

## Author

**Kaviya M**
Aspiring Python & Django Developer
GitHub: [Kaviya-MV](https://github.com/Kaviya-MV)

---

⭐ If you find this project useful, feel free to star the repository!
