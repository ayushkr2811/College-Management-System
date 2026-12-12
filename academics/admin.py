
from django.contrib import admin
from .models import Course, Subject


class SubjectInline(admin.TabularInline):
    model = Subject
    extra = 1


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'code',
        'department',
        'duration_years',
        'total_semesters',
        'is_active'
    )

    search_fields = ('name', 'code')

    list_filter = (
        'department',
        'duration_years',
        'is_active'
    )

    inlines = [SubjectInline]


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'code',
        'course',
        'semester',
        'credits',
        'subject_type',
        'is_active'
    )

    search_fields = (
        'name',
        'code',
        'course__name'
    )

    list_filter = (
        'course',
        'semester',
        'subject_type',
        'is_active'
    )
