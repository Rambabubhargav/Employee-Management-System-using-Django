from django.db import models
from django.utils import timezone


class profile(models.Model):

    emp_id = models.CharField(
        max_length=20,
        unique=True,
        blank=True
    )

    emp_name = models.CharField(
        max_length=100
    )

    emp_mobile = models.CharField(
        max_length=10
    )

    emp_email = models.EmailField(
        unique=True
    )

    emp_salary = models.FloatField()

    emp_image = models.ImageField(
        upload_to='employees/images/',
        blank=True,
        null=True
    )

    emp_resume = models.FileField(
        upload_to='employees/resumes/',
        blank=True,
        null=True
    )

    DEPARTMENT_CHOICES = [
        ('HR', 'HR'),
        ('IT', 'IT'),
        ('SALES', 'SALES'),
        ('FINANCE', 'FINANCE'),
    ]

    emp_department = models.CharField(
        max_length=20,
        choices=DEPARTMENT_CHOICES
    )

    STATUS_CHOICES = [
        ('ACTIVE', 'ACTIVE'),
        ('INACTIVE', 'INACTIVE'),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )

    joining_date = models.DateField(
        default=timezone.now
    )

    def __str__(self):
        return f"{self.emp_id} - {self.emp_name}"
class PerformanceReview(models.Model):

    employee = models.ForeignKey(profile, on_delete=models.CASCADE)

    review_date = models.DateField(auto_now_add=True)

    rating = models.IntegerField()  # 1 to 5

    comments = models.TextField()

    reviewer_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.employee.emp_name} - {self.rating}"