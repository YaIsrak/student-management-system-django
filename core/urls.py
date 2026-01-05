from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('sms/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('sms/dashboard/students/', views.admin_students, name='admin_students',),
    path('sms/dashboard/teachers/', views.admin_teachers, name='admin_teachers',),

    path('sms/dashboard/add-student/', views.add_student, name='add_student',),
    path('sms/dashboard/add-teacher/', views.add_teacher, name='add_teacher',),

    path('sms/dashboard/edit-student/<int:id>/', views.edit_student, name='edit_student',),
    path('sms/dashboard/edit-teacher/<int:id>/', views.edit_teacher, name='edit_teacher',),
]
