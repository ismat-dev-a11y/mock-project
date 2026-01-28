from django.db import models
from django.contrib.auth.models import AbstractUser
import random
from django.utils import timezone

class UserProfile(AbstractUser):
    ROLE_STATUS = [
        ('teacher', 'Teacher'),
        ('student', 'Student'),
        ('admin', 'Admin')
    ]

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_STATUS, default='admin')

    otp_code = models.CharField(max_length=6, blank=True, null=True)
    otp_created_at = models.DateTimeField(blank=True, null=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']



    def __str__(self):
        return f"{self.email} ({self.role})"