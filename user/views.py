from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

def register(request):
    if request.method == "POST":
        User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )
        return redirect('login')
    return render(request, 'register.html')


def user_login(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('dashboard')
    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('login')


from django.contrib.auth.decorators import login_required
from courses.models import Course, Enrollment, Lesson, LessonProgress
from django.db.models import Count

@login_required
def dashboard(request):
    enrollments = Enrollment.objects.filter(user=request.user)
    courses_data = []

    for enrollment in enrollments:
        course = enrollment.course
        total_lessons = Lesson.objects.filter(module__course=course).count()
        completed_lessons = LessonProgress.objects.filter(
            user=request.user, 
            lesson__module__course=course, 
            completed=True
        ).count()
        
        progress = 0
        if total_lessons > 0:
            progress = int((completed_lessons / total_lessons) * 100)
            
        courses_data.append({
            'course': course,
            'progress': progress,
            'is_paid': enrollment.is_paid
        })

    # Simple recommendation: courses user is not enrolled in
    enrolled_course_ids = enrollments.values_list('course_id', flat=True)
    recommended_courses = Course.objects.exclude(id__in=enrolled_course_ids)[:3]

    return render(request, 'dashboard.html', {
        'courses_data': courses_data,
        'recommended_courses': recommended_courses
    })
