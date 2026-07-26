from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.login_page, name="login"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("logout/", views.logout_page, name="logout"),

    path("register-student/", views.register_student, name="register_student"),
    path("students/", views.student_list, name="student_list"),
    
    path(
        "attendance-records/",
        views.attendance_records,
        name="attendance_records"
    ),
    path(
        "edit-student/<int:id>/",
        views.edit_student,
        name="edit_student"
    ),

    path(
        "delete-student/<int:id>/",
        views.delete_student,
        name="delete_student"
    ),
    path(
        "capture-face/<int:id>/",
        views.capture_face,
        name="capture_face"
    ),
    
    path("train-model/", views.train_model, name="train_model"),
    path(
        "mark-attendance/",
        views.mark_attendance,
        name="mark_attendance",
    ),
]