# progression/models.py
from django.db import models
from django.conf import settings

class SuiviProgression(models.Model):
    membre = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    poids_kg = models.FloatField(null=True, blank=True)
    tour_taille_cm = models.FloatField(null=True, blank=True)
    notes = models.TextField(blank=True)
    coach = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL, null=True,
        related_name='fiches_seance'
    )

# Create your models here.
