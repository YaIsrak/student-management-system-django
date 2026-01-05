from django.contrib import admin
from .models import Course

# Register your models here.
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'course_code', 'instructor', 'status')
    list_filter = ('status', 'credits', 'created_at')
    list_editable = ('status','instructor')
    search_fields = ('title', 'course_code', 'instructor__username')
    ordering = ('-created_at',)


admin.site.register(Course, CourseAdmin)