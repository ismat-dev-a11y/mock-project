from django.db import models
from datetime import timedelta
from apps.users.models import UserProfile
from rest_framework.exceptions import ValidationError

class Test(models.Model):
    title = models.CharField(max_length=100)
    teacher = models.ForeignKey(
        UserProfile,
        on_delete=models.CASCADE,
        related_name='tests'
    )
    duration_minutes = models.PositiveIntegerField()
    is_active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if not (5 <= self.duration_minutes <= 180):
            raise ValidationError("Duration must be between 5 and 180 minutes")

    def __str__(self):
        return self.title

class Question(models.Model):
    OPTIONS = [
        ('A', 'A'),
        ('B', 'B'),
        ('C', 'C'),
        ('D', 'D'),
    ]

    test = models.ForeignKey(
        Test,
        on_delete=models.CASCADE,
        related_name='questions'
    )
    text = models.TextField()

    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)

    correct_option = models.CharField(
        max_length=1,
        choices=OPTIONS
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.test.title} - {self.text[:30]}"