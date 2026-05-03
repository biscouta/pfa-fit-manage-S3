from django.db import models
from django.conf import settings

class FormulaAbonnement(models.Model):
    TYPES = [
        ('mensuel', 'Mensuel'),
        ('annuel', 'Annuel'),
        ('seance', 'A la séance'),
    ]
    nom = models.CharField(max_length=100)
    type_formule = models.CharField(max_length=10, choices=TYPES)
    prix = models.DecimalField(max_digits=8, decimal_places=2)
    duree_jours = models.IntegerField()

    def __str__(self):
        return f"{self.nom} - {self.prix} DH"


class Abonnement(models.Model):
    membre = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='abonnements'
    )
    formule = models.ForeignKey(
        FormulaAbonnement,
        on_delete=models.PROTECT
    )
    date_debut = models.DateField()
    date_fin = models.DateField()
    actif = models.BooleanField(default=True)
    date_creation = models.DateTimeField(auto_now_add=True)

    def est_expire(self):
        from django.utils import timezone
        return self.date_fin < timezone.now().date()

    def __str__(self):
        return f"{self.membre.username} - {self.formule.nom}"