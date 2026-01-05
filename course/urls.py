from django.urls import path
from . import views

urlpatterns = [
    path('sms/dashboard/courses/', views.admin_courses, name='admin_courses',),
    path('sms/dashboard/add-course/', views.add_course, name='add_course',),
    path('sms/dashboard/edit-course/<str:code>/', views.edit_course, name='edit_course',),
    path('sms/dashboard/delete-course/<str:code>/', views.delete_course, name='delete_course',),
]
