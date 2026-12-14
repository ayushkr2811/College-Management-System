
from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Student(models.Model):

    class Gender(models.TextChoices):
        MALE = 'MALE', 'Male'
        FEMALE = 'FEMALE', 'Female'
        OTHER = 'OTHER', 'Other'

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='student_profile'
    )
    course = models.ForeignKey(
    'academics.Course',
    on_delete=models.PROTECT,
    related_name='students'
    )
    department = models.ForeignKey(
    'departments.Department',
    on_delete=models.PROTECT,
    related_name='students'
    )

    enrollment_number = models.CharField(
        max_length=20,
        unique=True
    )

    date_of_birth = models.DateField()

    gender = models.CharField(
        max_length=10,
        choices=Gender.choices
    )

    phone_number = models.CharField(max_length=15)

    address = models.TextField()

    admission_date = models.DateField()

    semester = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(8)
        ]
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.enrollment_number} - {self.user.get_full_name()}"
