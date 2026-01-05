from django.contrib import admin
from .models import Student
from .models import Attendance

# Register your models here.

class AttendanceAdmin(admin.ModelAdmin):
    search_fields = ('course__title', 'date')
    ordering = ('course', 'date')

admin.site.register(Student)
admin.site.register(Attendance, AttendanceAdmin)