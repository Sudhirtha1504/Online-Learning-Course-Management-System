from django.urls import path
from .views import enroll_free_course, course_list, course_detail, add_review, lesson_detail

urlpatterns = [
    # path('dashboard/', dashboard, name='dashboard'), # Removed in favor of user app dashboard
    path('courses/', course_list, name='course_list'),
    path('courses/<int:course_id>/', course_detail, name='course_detail'),
    path('courses/<int:course_id>/review/', add_review, name='add_review'),
    path('lessons/<int:lesson_id>/', lesson_detail, name='lesson_detail'),
    path('enroll/<int:course_id>/', enroll_free_course, name='enroll_free_course'),
]
