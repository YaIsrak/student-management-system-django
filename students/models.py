from django.db import models
from account.models import Account
from django.db.models import ForeignKey
from course.models import Course

# Create your models here.
class Student(models.Model):
    user = ForeignKey(Account, on_delete=models.CASCADE)
    enrolled_courses = models.ManyToManyField(Course, related_name='students')


    def __str__(self):
        return f"{self.user.username} - {self.user.email}"

class Attendance(models.Model):
    course = ForeignKey(Course, on_delete=models.CASCADE)
    students = models.ManyToManyField(Student, related_name='attendances')
    date = models.DateField()

    STATUSES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    ]
    status = models.CharField(max_length=10, choices=STATUSES, default='Absent')

    def __str__(self):
        return f"Attendance for {self.course.title} on {self.date}"
