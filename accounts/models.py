from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    ACCOUNT_TYPE_CHOICES = [
        ('member', 'Member'),
        ('founder', 'Founder'),
    ]

    ROLE_CHOICES = [
        ('lead_designer', 'Lead Designer'),
        ('designer', 'Designer'),
        ('developer', 'Developer'),
        ('qa_engineer', 'QA Engineer'),
        ('product_manager', 'Product Manager'),
        ('marketing', 'Marketing'),
    ]

    email = models.EmailField(unique=True)
    account_type = models.CharField(max_length=10, choices=ACCOUNT_TYPE_CHOICES, default='member')
    role = models.CharField(max_length=30, choices=ROLE_CHOICES, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    bio = models.TextField(blank=True)
    is_online = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip() or self.email

    @property
    def completed_tasks_count(self):
        return self.assigned_tasks.filter(status='done').count()

    @property
    def hours_logged(self):
        from tasks.models import TimeLog
        total = self.timelogs.aggregate(total=models.Sum('hours'))['total']
        return total or 0
