from django.db import models
from django.conf import settings

class Reporting(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    auteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    type_rapport = models.CharField(max_length=50, choices=[
        ('financier', 'Financier'),
        ('membres', 'Membres'),
        ('cours', 'Cours'),
        ('performance', 'Performance'),
    ])

    def __str__(self):
        return self.titre
