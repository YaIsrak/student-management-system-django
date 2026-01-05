from django.shortcuts import render
from course.models import Course
from course.form import CourseForm
from django.shortcuts import redirect
from django.contrib import messages

# Create your views here.
def home(request):
    return render(request, 'index.html')

# views
def admin_dashboard(request):
    return render(request, 'admin/dashboard.html')

# students
def admin_students(request):
    return render(request, 'admin/students.html')
def add_student(request):
    return render(request, 'admin/student-add.html')
def edit_student(request, id):
    return render(request, 'admin/student-edit.html')

# teachers
def admin_teachers(request):
    return render(request, 'admin/teachers.html')
def add_teacher(request):
    return render(request, 'admin/teacher-add.html')
def edit_teacher(request, id):
    return render(request, 'admin/teacher-edit.html')