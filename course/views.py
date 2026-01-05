from django.shortcuts import render
from django.shortcuts import redirect
from django.contrib import messages
from .models import Course
from .form import CourseForm

# Create your views here.
# admin side
def admin_courses(request):
    courses = Course.objects.all()

    context = {
        'courses': courses
    }
    return render(request, 'admin/courses.html', context)

def add_course(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, f'Course {form.cleaned_data["course_code"]} added successfully.')
            return redirect('admin_courses')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CourseForm()
    return render(request, 'admin/course-add.html', {'form': form})

def delete_course(request, code):
    try:
        course = Course.objects.get(course_code=code)
        course.delete()
        messages.success(request, f'Course {code} deleted successfully.')
    except Course.DoesNotExist:
        messages.error(request, f'Course {code} does not exist.')
    return redirect('admin_courses')

def edit_course(request, code):
    course = Course.objects.get(course_code=code)
    try:
        if request.method == 'POST':
            form = CourseForm(request.POST, instance=course)
            if form.is_valid():
                form.save()
                messages.success(request, f'Course {code} updated successfully.')
                return redirect('admin_courses')
            else:
                messages.error(request, 'Please correct the errors below.')
        else:
            form = CourseForm(instance=course)
        return render(request, 'admin/course-edit.html', {'form': form, 'course': course})
    except Course.DoesNotExist:
        messages.error(request, f'Course {code} does not exist.')
        return redirect('admin_courses')
