from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Course, Enrollment, LessonProgress, Module, Review, Lesson

@login_required
def lesson_detail(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    course = lesson.module.course
    
    # Check enrollment
    if not Enrollment.objects.filter(user=request.user, course=course).exists():
        return redirect('course_detail', course_id=course.id)
        
    # Mark progress (simple: viewing = completed for demo)
    LessonProgress.objects.get_or_create(user=request.user, lesson=lesson, defaults={'completed': True})
    
    return render(request, 'lesson_detail.html', {
        'lesson': lesson,
        'course': course
    })

@login_required
def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    # Check if enrolled
    enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
    is_enrolled = enrollment is not None
    is_completed = enrollment.completed if enrollment else False
    
    # If Paid Course and Not Enrolled/Paid -> Redirect to Pay/Enroll
    # (Assuming free courses auto-enroll or have separate button)
    
    modules = Module.objects.filter(course=course)
    reviews = Review.objects.filter(course=course)
    
    return render(request, 'course_detail.html', {
        'course': course,
        'modules': modules,
        'is_enrolled': is_enrolled,
        'is_completed': is_completed,
        'reviews': reviews
    })

@login_required
def add_review(request, course_id):
    if request.method == "POST":
        course = get_object_or_404(Course, id=course_id)
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        
        # Only allow if enrolled (and optionally completed based on requirements, 
        # but let's just ensure enrolled for now or strict 'completed' if requested)
        enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
        
        if enrollment and enrollment.completed:
            Review.objects.create(
                user=request.user,
                course=course,
                rating=rating,
                comment=comment
            )
    
    return redirect('course_detail', course_id=course_id)

@login_required
def enroll_free_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    Enrollment.objects.get_or_create(user=request.user, course=course)
    return redirect('dashboard')



def course_list(request):
    courses = Course.objects.all()
    return render(request, 'course_list.html', {
        'courses': courses
    })
