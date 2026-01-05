from django.db import models
from django.db.models import ForeignKey
from account.models import Account

# Create your models here.
class Course(models.Model):
    title = models.CharField(max_length=200)
    course_code = models.CharField(max_length=20, unique=True)
    description = models.TextField()
    credits = models.IntegerField()

    STATUSES = [
        ('ACTIVE', 'Active'),
        ('INACTIVE', 'Inactive'),
        ('ARCHIVED', 'Archived')
    ]
    status = models.CharField(max_length=10, choices=STATUSES, default='ACTIVE')
    instructor = ForeignKey(Account, on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title