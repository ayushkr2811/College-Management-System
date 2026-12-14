
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError


class Course(models.Model):

    name = models.CharField(max_length=150)

    code = models.CharField(
        max_length=20,
        unique=True
    )

    department = models.ForeignKey(
        'departments.Department',
        on_delete=models.PROTECT,
        related_name='courses'
    )

    duration_years = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(6)
        ]
    )

    total_semesters = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(12)
        ]
    )

    description = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.code})"


class Subject(models.Model):

    class SubjectType(models.TextChoices):
        THEORY = 'THEORY', 'Theory'
        PRACTICAL = 'PRACTICAL', 'Practical'
        ELECTIVE = 'ELECTIVE', 'Elective'

    course = models.ForeignKey(
        Course,
        on_delete=models.PROTECT,
        related_name='subjects'
    )

    name = models.CharField(max_length=150)

    code = models.CharField(max_length=20)

    semester = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(12)
        ]
    )

    credits = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        validators=[
            MinValueValidator(0.5),
            MaxValueValidator(10.0)
        ]
    )

    subject_type = models.CharField(
        max_length=10,
        choices=SubjectType.choices,
        default=SubjectType.THEORY
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['course', 'code'],
                name='unique_subject_code_per_course'
            )
        ]

    def clean(self):
        super().clean()

        if (
            self.course_id
            and self.semester > self.course.total_semesters
        ):
            raise ValidationError({
                'semester': (
                    'Subject semester cannot exceed '
                    'the course total semesters.'
                )
            })

    def __str__(self):
        return f"{self.name} ({self.code})"


class StudentSubjectEnrollment(models.Model):

    class EnrollmentStatus(models.TextChoices):
        ENROLLED = 'ENROLLED', 'Enrolled'
        COMPLETED = 'COMPLETED', 'Completed'
        WITHDRAWN = 'WITHDRAWN', 'Withdrawn'

    student = models.ForeignKey(
        'students.Student',
        on_delete=models.PROTECT,
        related_name='subject_enrollments'
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.PROTECT,
        related_name='student_enrollments'
    )

    academic_year = models.CharField(max_length=9)

    status = models.CharField(
        max_length=10,
        choices=EnrollmentStatus.choices,
        default=EnrollmentStatus.ENROLLED
    )

    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'subject', 'academic_year'],
                name='unique_student_subject_academic_year'
            )
        ]

    def clean(self):
        super().clean()

        if (
            self.student_id
            and self.subject_id
            and self.student.course_id != self.subject.course_id
        ):
            raise ValidationError(
                'Student and subject must belong to the same course.'
            )

    def __str__(self):
        return (
            f"{self.student.enrollment_number} - "
            f"{self.subject.code} - {self.academic_year}"
        )
