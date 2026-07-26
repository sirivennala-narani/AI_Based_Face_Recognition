# AI Face Recognition Attendance System

## Overview

The AI Face Recognition Attendance System is a web-based application developed using Django and OpenCV. It automates the attendance process by recognizing students through facial recognition technology. The system eliminates manual attendance, reduces proxy attendance, and maintains attendance records securely.

---

## Features

- Student Registration
- Face Image Capture
- Face Recognition Model Training
- Real-Time Face Recognition
- Automatic Attendance Marking
- Attendance Records Management
- Secure Admin Login
- Responsive User Interface

---

## Technologies Used

### Frontend
- HTML5
- CSS3
- Bootstrap 5
- Bootstrap Icons

### Backend
- Python
- Django

### Computer Vision
- OpenCV
- Haar Cascade Classifier
- LBPH Face Recognizer

### Database
- SQLite

---

## Project Structure

```
AI_Attendance_System/
│
├── attendance/
│   ├── migrations/
│   ├── haarcascade/
│   ├── static/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── face_capture.py
│   ├── train_model.py
│   └── recognize_face.py
│
├── attendance_system/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── media/
│   ├── dataset/
│   └── trainer/
│
├── static/
├── templates/
├── manage.py
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI_Attendance_System.git
cd AI_Attendance_System
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply Migrations

```bash
python manage.py migrate
```

### 6. Create an Admin Account

```bash
python manage.py createsuperuser
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

```
http://127.0.0.1:8000/
```

---

## Usage

1. Log in as an administrator.
2. Register a new student.
3. Capture face images for the student.
4. Train the face recognition model.
5. Select **Take Attendance** to recognize faces and record attendance automatically.
6. View attendance records from the dashboard.

---

## Dataset

Captured face images are stored in:

```
media/dataset/
```

The trained face recognition model is stored in:

```
media/trainer/trainer.yml
```

---

## Attendance Records

The system stores the following information for each attendance entry:

- Student ID
- Student Name
- Date
- Attendance Status

---

## Future Improvements

- Export attendance reports to Excel and PDF
- Email attendance reports
- Cloud database integration
- Multi-camera support
- Deep learning-based face recognition
- Attendance analytics dashboard
- Mobile application support

---

## Requirements

- Python 3.x
- Django
- OpenCV
- NumPy
- Pillow

Install all required packages using:

```bash
pip install -r requirements.txt
```

---

## License

This project is developed for educational purposes.

---
## Screenshots

### Home Page
<img width="959" height="412" alt="Screenshot 2026-07-26 120039" src="https://github.com/user-attachments/assets/7d2b997d-32ca-440b-8521-d8c61d008b1c" />

### Login Page
<img width="959" height="404" alt="Screenshot 2026-07-26 120125" src="https://github.com/user-attachments/assets/365eca2a-824a-4c36-a877-64f7925aa21c" />

### Dashboard
<img width="959" height="418" alt="Screenshot 2026-07-26 120153" src="https://github.com/user-attachments/assets/53146910-71b4-4f39-931d-2ddf7c47d099" />

### Student Registration
<img width="959" height="412" alt="Screenshot 2026-07-26 120232" src="https://github.com/user-attachments/assets/e15cad36-da6f-4117-84e9-13017ebd65c0" />

### Student List
<img width="959" height="414" alt="Screenshot 2026-07-26 120250" src="https://github.com/user-attachments/assets/ebb8c97f-9674-4a66-819c-b3f743715438" />

### Face Capture
<img width="959" height="415" alt="Screenshot 2026-07-26 120341" src="https://github.com/user-attachments/assets/0a64fde8-51a7-4a83-96c0-3c82c6d59957" />

### Model Training
<img width="959" height="411" alt="Screenshot 2026-07-26 120357" src="https://github.com/user-attachments/assets/247b8543-303c-4df4-8792-05d0b592f6b5" />

### Attendance Records
<img width="958" height="411" alt="Screenshot 2026-07-26 120410" src="https://github.com/user-attachments/assets/dd4d5e21-50b8-488e-bd06-43751ee8f3bf" />

### Face Recognition
<img width="959" height="413" alt="Screenshot 2026-07-26 120512" src="https://github.com/user-attachments/assets/d021e40b-6033-4c02-b8f3-53f2e87c5261" />


Computer Science Engineering (Artificial Intelligence and Machine Learning)
