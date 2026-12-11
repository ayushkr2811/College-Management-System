from django.conf import settings
from django.db import models


class Faculty(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='faculty_profile'
    )

    department = models.ForeignKey(
        'departments.Department',
        on_delete=models.PROTECT,
        related_name='faculty_members'
    )

    employee_id = models.CharField(
        max_length=20,
        unique=True
    )

    designation = models.CharField(max_length=100)

    qualification = models.CharField(max_length=150)

    specialization = models.CharField(max_length=150)

    phone_number = models.CharField(max_length=15)

    date_of_joining = models.DateField()

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.employee_id} - {self.user.get_full_name()}"