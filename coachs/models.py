from django.db import models
from django.conf import settings


class Coach(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    specialites = models.CharField(max_length=200, blank=True)
    experience_annees = models.PositiveIntegerField(default=0)
    certifications = models.TextField(blank=True)
    tarif_horaire = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"Coach {self.user.get_full_name()}"


class SeanceCoach(models.Model):
    STATUTS = [
        ('planifiee', 'Planifiée'),
        ('terminee', 'Terminée'),
        ('annulee', 'Annulée'),
    ]
    coach = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='seances_coach'
    )
    membre = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='seances_membre'
    )
    date_heure = models.DateTimeField()
    duree_minutes = models.PositiveIntegerField(default=60)
    description = models.TextField(blank=True)
    statut = models.CharField(max_length=15, choices=STATUTS, default='planifiee')
    date_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_heure']

    def __str__(self):
        return f"Séance {self.coach} → {self.membre} le {self.date_heure:%d/%m/%Y}"
