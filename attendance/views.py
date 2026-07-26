from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import StudentForm
from .models import Student, Attendance
from django.shortcuts import get_object_or_404
from django.contrib import messages
from .face_capture import capture_student_faces
from .train_model import train_faces
from attendance.recognize_face import recognize_face
from django.utils import timezone

import os
import shutil
from django.conf import settings
from django.contrib import messages

import threading



def home(request):
    return render(request, "home.html")

def login_page(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("dashboard")

        return render(request, "login.html", {
            "error": "Invalid username or password."
        })

    return render(request, "login.html")


@login_required(login_url="login")
def dashboard(request):
    return render(request, "dashboard.html")

@login_required(login_url='login')
def register_student(request):

    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("student_list")

    else:
        form = StudentForm()

    return render(request,
                  "register_student.html",
                  {"form": form})


@login_required(login_url='login')
def student_list(request):

    students = Student.objects.all()

    return render(request,
                  "student_list.html",
                  {"students": students})

@login_required(login_url="login")
def attendance_records(request):

    records = Attendance.objects.select_related("student").all()

    return render(
        request,
        "attendance_records.html",
        {
            "records": records
        }
    )
    

@login_required(login_url="login")
def edit_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect("student_list")

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        "edit_student.html",
        {
            "form": form
        }
    )
    
    
@login_required(login_url="login")
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    # Delete student's face dataset
    dataset_path = os.path.join(
        settings.MEDIA_ROOT,
        "dataset",
        student.student_id
    )

    if os.path.exists(dataset_path):
        shutil.rmtree(dataset_path)

    # Delete student from database
    student.delete()

    messages.success(
        request,
        "Student deleted successfully. Please retrain the model."
    )

    return redirect("student_list")   


    
@login_required(login_url="login")
def capture_face(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == "POST":

        capture_student_faces(student.student_id)

        messages.success(request, "Face captured successfully!")

        return redirect("student_list")

    return render(
        request,
        "capture_face.html",
        {
            "student": student
        }
    ) 
    
@login_required(login_url="login")
def train_model(request):

    if request.method == "POST":
        train_faces()
        messages.success(request, "Face recognition model trained successfully!")
        return redirect("dashboard")

    return render(request, "train_model.html") 




@login_required(login_url="login")
def mark_attendance(request):
    print(f"Thread: {threading.get_ident()}")
    student_id = recognize_face()

    if student_id is None:
        messages.error(request, "No face recognized.")
        return redirect("dashboard")

    try:
        student = Student.objects.get(student_id=student_id)

        today = timezone.localdate()

        already_marked = Attendance.objects.filter(
            student=student,
            date=today
        ).exists()

        if already_marked:
            messages.warning(
                request,
                f"{student.name}'s attendance is already marked today."
            )
        else:
            Attendance.objects.create(
                student=student,
                status="Present"
            )

            messages.success(
                request,
                f"Attendance marked for {student.name}."
            )

    except Student.DoesNotExist:
        messages.error(request, "Student not found.")

    return redirect("dashboard")            

def logout_page(request):
    logout(request)
    return redirect("home")