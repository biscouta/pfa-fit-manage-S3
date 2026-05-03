from django.db import models
from django.conf import settings

class Membre(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date_naissance = models.DateField(null=True, blank=True)
    objectifs = models.TextField(blank=True)
    niveau_fitness = models.CharField(max_length=20, choices=[
        ('debutant', 'Débutant'),
        ('intermediaire', 'Intermédiaire'),
        ('avance', 'Avancé'),
    ], default='debutant')
    abonnement_actif = models.BooleanField(default=False)
    coach = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        null=True, 
        blank=True, 
        on_delete=models.SET_NULL, 
        related_name='eleves_personnels',
        limit_choices_to={'role': 'coach'}
    )

    def __str__(self):
        return f"Membre {self.user.get_full_name()}"
