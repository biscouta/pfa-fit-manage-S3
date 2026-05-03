# cours/models.py
from django.db import models
from django.conf import settings

class CoursCollectif(models.Model):
    titre = models.CharField(max_length=100)  # Zumba, Yoga, Musculation
    coach = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    date_heure = models.DateTimeField()
    duree_minutes = models.IntegerField()
    capacite_max = models.IntegerField()
    inscrits = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        through='Reservation',
        related_name='cours_inscrits'
    )

class Reservation(models.Model):
    STATUTS = [('confirmee', 'Confirmée'), ('attente', 'Liste d\'attente'), ('annulee', 'Annulée')]
    membre = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    cours = models.ForeignKey(CoursCollectif, on_delete=models.CASCADE)
    statut = models.CharField(max_length=15, choices=STATUTS, default='confirmee')
    date_reservation = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('membre', 'cours')  # Évite les doubles réservations

# Create your models here.
