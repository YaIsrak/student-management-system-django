from django import forms
from .models import Course
from account.models import Account

class CourseForm(forms.ModelForm):
    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('INACTIVE', 'Inactive'),
        ('ARCHIVED', 'Archived'),
    ]
    status = forms.ChoiceField(
        choices=STATUS_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Course
        fields = ['course_code', 'title', 'description', 'credits', 'instructor', 'status']

    def __init__(self, *args, **kwargs):
        super(CourseForm, self).__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control')

        self.fields['description'].widget.attrs.update({'rows': 4})

        # 🔥 THE IMPORTANT PART
        self.fields['instructor'].queryset = Account.objects.filter(
            is_teacher=True,
            is_active=True
        )