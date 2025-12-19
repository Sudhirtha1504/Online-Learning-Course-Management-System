from django.contrib import admin
from .models import (
    Course,
    Module,
    Lesson,
    Enrollment,
    LessonProgress,
    Review
)

# -------------------------------
# COURSE ADMIN
# -------------------------------
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'price', 'is_paid')
    list_filter = ('is_paid',)
    search_fields = ('title',)
    ordering = ('id',)


# -------------------------------
# MODULE ADMIN
# -------------------------------
@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'course')
    list_filter = ('course',)
    search_fields = ('title',)


# -------------------------------
# LESSON ADMIN
# -------------------------------
@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'module')
    list_filter = ('module',)
    search_fields = ('title',)


# -------------------------------
# ENROLLMENT ADMIN
# -------------------------------
@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'course', 'completed')
    list_filter = ('completed', 'course')
    search_fields = ('user__username', 'course__title')


# -------------------------------
# LESSON PROGRESS ADMIN
# -------------------------------
@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'lesson', 'completed')
    list_filter = ('completed',)
    search_fields = ('user__username', 'lesson__title')


# -------------------------------
# REVIEW ADMIN
# -------------------------------
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'course', 'rating')
    list_filter = ('rating',)
    search_fields = ('user__username', 'course__title')
