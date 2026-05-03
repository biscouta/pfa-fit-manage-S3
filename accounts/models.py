from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLES = [
        ('admin', 'Administrateur'),
        ('gestionnaire', 'Secretaire/Gestionnaire'),
        ('coach', 'Coach'),
        ('membre', 'Membre'),
    ]
    role = models.CharField(max_length=20, choices=ROLES, default='membre')
    telephone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.username} ({self.role})"